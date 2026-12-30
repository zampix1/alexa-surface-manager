"""Local readback of synthetic switched lamps. No cloud or control calls."""

from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from test_c3_confirm_gating import FakeHass, fa
from test_panel_bound_preview import Request, panel
from test_panel_inventory_pages import PageView
from test_panel_lifecycle import Conflict


MASTER, POWER, BULB = "light.fixture_master", "switch.fixture_power", "light.fixture_bulb"
BINDING = dict(master_entity=MASTER, power_entity=POWER, feature_entity=BULB)


def state(value, stamp, **attrs):
    return SimpleNamespace(state=value, attributes=attrs, last_reported=stamp, last_changed=stamp)


class LightReadback(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.policy = self.folder / fa.DOMAIN / "semantic_devices.yaml"
        self.policy.parent.mkdir()
        self.save(BINDING)
        self.hass = FakeHass(tmp.name)
        self.runtime = self.hass.data[fa.DOMAIN]
        self.runtime.update({
            panel.DATA_CLIENT: object(), panel.CONF_OUTPUT_DIR: ".", panel.DATA_PANEL_REGISTERED: True,
        })
        self.request = Request(hass_user=SimpleNamespace(is_admin=True, is_active=True))
        self.request.app = {"hass": self.hass}
        self.request.query = {"light_status": "1"}
        self.earlier = datetime.now(timezone.utc) - timedelta(minutes=5)
        self.later = self.earlier + timedelta(seconds=1)
        self.states = self.hass.states = {
            POWER: state("on", self.earlier), BULB: state("on", self.later, friendly_name="private"),
        }

    def save(self, *rows):
        self.policy.write_text(json.dumps({"semantic_devices": rows}), encoding="utf-8")

    async def read(self):
        code, result = await PageView().get(self.request)
        self.assertEqual(code, 200)
        return result

    async def check(self, status, value=None):
        data = await self.read()
        row, = data["rows"]
        self.assertEqual((row["status"], row["bulb_state"]), (status, value))
        self.assertEqual(row["master_entity"], MASTER)
        return row

    async def test_reported_and_minimal(self):
        row = await self.check("reported", "on")
        self.assertEqual(row["reported_at"], self.later.timestamp())
        for forbidden in (POWER, BULB, "private"):
            self.assertNotIn(forbidden, json.dumps(row))
        self.states[BULB] = state("off", self.later + timedelta(seconds=2))
        await self.check("reported", "off")

    async def test_open_relay_overrides_cached_on_even_if_unreachable(self):
        self.states[POWER] = state("off", self.later)
        await self.check("power_off", "on")
        self.states[BULB] = state("unavailable", self.later)
        row = await self.check("power_off", "on")
        self.assertEqual(row["reported_at"], self.later.timestamp())
        del self.states[BULB]
        await self.check("power_off")

    async def test_reconnect_needs_new_report_not_value_change(self):
        self.states[POWER] = state("on", self.later)
        await self.check("waiting", "on")
        self.states[BULB].last_reported += timedelta(seconds=2)
        await self.check("reported", "on")
        self.states[BULB].last_reported = self.earlier
        await self.check("waiting", "on")

    async def test_missing_and_future_timestamps(self):
        self.states[BULB] = state("on", None)
        await self.check("waiting")
        self.states[BULB] = state("on", self.later + timedelta(days=1))
        await self.check("waiting")
        self.states[POWER].last_changed = None
        self.states[BULB] = state("off", self.later)
        await self.check("waiting", "off")

    async def test_unknown_or_unreliable_power_never_proves_on_or_off(self):
        for relay in (None, state("unavailable", self.earlier), state("off", self.earlier, restored=True),
                      state("on", self.earlier, assumed_state=True)):
            self.states[POWER] = relay
            await self.check("power_unknown", "on")

    async def test_estimate_and_restoration_do_not_replace_history(self):
        await self.check("reported", "on")
        self.states[BULB] = state("off", self.later + timedelta(seconds=1), assumed_state=True)
        self.assertEqual((await self.check("estimated", "on"))["estimate"], "off")
        self.states[BULB] = state("off", self.later + timedelta(seconds=2), restored=True)
        await self.check("waiting", "on")
        self.states[BULB] = state("unknown", self.later)
        await self.check("bulb_unavailable", "on")
        self.save(dict(BINDING, power_entity="switch.other"))
        await self.check("power_unknown")

    async def test_policy_absent_ambiguous_invalid_or_outside_root(self):
        self.save(BINDING, BINDING)
        self.assertEqual((await self.read())["rows"], [])
        self.save(dict(BINDING, power_entities=[POWER, "switch.second"]))
        self.assertEqual((await self.read())["rows"], [])
        self.policy.write_text("[", encoding="utf-8")
        self.assertFalse((await self.read())["available"])
        self.policy.unlink()
        self.assertEqual((await self.read())["rows"], [])
        (self.folder / "semantic_devices.yaml").write_text(json.dumps({"semantic_devices": [BINDING]}))
        self.assertEqual(panel._read_light_bindings(str(self.folder)), [])

    async def test_malformed_binding_structure_is_not_an_empty_installation(self):
        for payload in ({"other": []}, {"semantic_devices": "invalid"},
                        {"semantic_devices": [BINDING, "invalid"]}):
            with self.subTest(payload=payload):
                self.policy.write_text(json.dumps(payload), encoding="utf-8")
                data = await self.read()
                self.assertFalse(data["available"])
                self.assertEqual(data["rows"], [])
        self.save()
        self.assertTrue((await self.read())["available"])

    async def test_admin_and_reload_checks(self):
        self.request["hass_user"].is_admin = False
        with self.assertRaises(panel.Unauthorized):
            await self.read()
        self.request["hass_user"].is_admin = True

        async def change_account(job, *args):
            self.runtime[panel.DATA_CLIENT] = object()
            return job(*args)

        self.hass.async_add_executor_job = change_account
        with patch.object(panel.web, "HTTPConflict", Conflict, create=True), self.assertRaises(Conflict):
            await self.read()
        self.assertNotIn("_light_observations", self.runtime)
