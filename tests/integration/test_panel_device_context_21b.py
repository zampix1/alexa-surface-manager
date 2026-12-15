"""First-use and device detail API, using fake HA registries and local reports."""
from datetime import datetime
from enum import Enum
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import AsyncMock, Mock

from test_c3_confirm_gating import FakeCall, FakeHass, fa
from test_panel_bound_preview import Request, panel
from test_panel_inventory_pages import inventory, PageView


def amp_entry(address="fixture", *, state="loaded", disabled=None):
    return SimpleNamespace(
        state=state, disabled_by=disabled,
        data={"email": address, "password": "do-not-export", "oauth": {"token": "private"}},
    )


class EntryState(Enum):
    LOADED = "loaded"
    NOT_LOADED = "not_loaded"


class DeviceContextTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.hass = FakeHass(tmp.name)
        self.client = fa.AlexaCloudClient(self.hass)
        self.client._async_login = AsyncMock(side_effect=AssertionError("unexpected sign-in"))
        self.runtime = self.hass.data[fa.DOMAIN]
        self.runtime.update({
            panel.DATA_CLIENT: self.client, panel.CONF_OUTPUT_DIR: ".", panel.DATA_PANEL_REGISTERED: True,
            fa.CONF_ROOM_NAME_MAP: {"Workroom": "Library"},
        })
        self.entries = Mock(return_value=[amp_entry()])
        self.hass.config_entries = SimpleNamespace(async_entries=self.entries)
        self.states, self.entities, self.devices = {}, {}, {}
        self.hass.states = self.states
        self.hass._entity_registry = SimpleNamespace(async_get=self.entities.get)
        self.hass._device_registry = SimpleNamespace(async_get=self.devices.get)
        areas = {"a": SimpleNamespace(name="Workroom"), "b": SimpleNamespace(name="Study")}
        self.hass._area_registry = SimpleNamespace(async_get_area=areas.get)
        self.request = Request(hass_user=SimpleNamespace(is_admin=True, is_active=True))
        self.request.app = {"hass": self.hass}
        self.path = self.root / "inventory_20260101_120000.json"

    async def get(self, **params):
        self.request.query = params
        status, body = await PageView().get(self.request)
        self.assertEqual(status, 200)
        self.client._async_login.assert_not_awaited()
        return body

    async def test_setup_resolves_local_entry_without_disclosing_selector_or_signing_in(self):
        for entries, selector, expected in (
            ([], None, "missing"),
            ([amp_entry()], None, "loaded"),
            ([amp_entry(state=EntryState.LOADED)], None, "loaded"),
            ([amp_entry(state=EntryState.NOT_LOADED)], None, "unloaded"),
            ([amp_entry(state="setup_retry")], None, "unloaded"),
            ([amp_entry(disabled="user")], "fixture", "disabled"),
            ([amp_entry()], "fixt", "unmatched"),
            ([amp_entry(), amp_entry("other")], None, "ambiguous"),
            ([amp_entry(), amp_entry()], "fixture", "ambiguous"),
            ([amp_entry(), amp_entry("other")], "  FIXTURE ", "loaded"),
        ):
            with self.subTest(expected=expected):
                self.entries.return_value = entries
                self.client.account = selector
                result = await self.get()
                self.entries.assert_called_with("alexa_media")
                self.assertEqual(result["setup"], {
                    "amp": expected, "account_selected": bool(selector), "session": "unknown",
                    "session_at": None, "session_current": False, "inventory_current": False,
                })
                self.assertNotIn("do-not-export", json.dumps(result))

    async def test_session_evidence_distinguishes_authentication_rate_limit_and_generic_errors(self):
        path = self.root / "check_alexa_session_20260101_120000.json"
        for payload, expected in (
            ({"ok": True, "status": "ok", "http_status": 200}, "ok"),
            ({"ok": False, "status": "error", "http_status": 401}, "expired"),
            ({"error": "Alexa session unavailable: no Alexa Media Player session cookies were found."}, "expired"),
            ({"http_status": 200, "errors": [{"message": "session expired", "data": "do-not-export"}]}, "expired"),
            ({"error": "Alexa throttled the GraphQL query (rate limit). http_status=429"}, "rate_limited"),
            ({"http_status": 429}, "rate_limited"),
            ({"errors": [{"extensions": {"errorCode": "UNOFFICIAL_CLIENT_TOO_MANY_REQUESTS"},
                          "message": "do-not-export"}]}, "rate_limited"),
            ({"http_status": 503, "error": "do-not-export"}, "error"),
            ({"status": "ok", "ok": True, "errors": [{"extensions": "do-not-export"}]}, "error"),
        ):
            with self.subTest(expected=expected):
                report = dict(payload, generated_at="2026-01-01T12:00:00")
                path.write_text(json.dumps(report), encoding="utf-8")
                self.runtime["last_check_alexa_session"] = report
                result = await self.get()
                self.assertEqual(result["setup"]["session"], expected)
                self.assertEqual(result["setup"]["session_at"], report["generated_at"])
                self.assertTrue(result["setup"]["session_current"])
                self.assertNotIn("do-not-export", json.dumps(result))
                self.assertEqual(result["reports"]["check_alexa_session"]["session_state"], expected)
                self.assertEqual("UNOFFICIAL_CLIENT_TOO_MANY_REQUESTS" in json.dumps(result), expected == "rate_limited")

    async def test_fresh_service_reports_remain_historical_after_runtime_reset(self):
        payload = inventory(1)
        self.client.async_fetch_inventory = AsyncMock(return_value=payload)
        self.client.async_check_session = AsyncMock(return_value={
            "status": "ok", "http_status": 200, "ok": True, "counts": {"endpoints": 1},
            "generated_at": datetime.now().isoformat(),
        })
        fa._async_register_services(self.hass)
        for action in (fa.SERVICE_CHECK_ALEXA_SESSION, fa.SERVICE_REFRESH_INVENTORY):
            await self.hass.services.handlers[action](FakeCall({}))
        setup = (await self.get())["setup"]
        self.assertTrue(setup["inventory_current"])
        self.assertTrue(setup["session_current"])
        self.runtime.pop("last_check_alexa_session")
        self.runtime["last_inventory"] = dict(self.runtime["last_inventory"], members=[])
        result = await self.get()
        self.assertTrue(result["reports"]["inventory"]["available"])
        self.assertFalse(result["setup"]["session_current"])
        self.assertFalse(result["setup"]["inventory_current"])

    async def test_reload_during_session_read_or_save_cannot_confirm_new_account(self):
        fa._async_register_services(self.hass)
        report = {"ok": True, "status": "ok", "counts": {"endpoints": 1}}
        for stage in ("read", "save"):
            self.runtime[panel.DATA_CLIENT] = self.client
            def reconfigure(*args):
                self.runtime[panel.DATA_CLIENT] = object()
                return report if stage == "read" else "report.json"
            self.client.async_check_session = AsyncMock(side_effect=reconfigure if stage == "read" else None,
                                                       return_value=report)
            self.client.async_write_report = AsyncMock(side_effect=reconfigure)
            await self.hass.services.handlers[fa.SERVICE_CHECK_ALEXA_SESSION](FakeCall({}))
            self.assertNotIn("last_check_alexa_session", self.runtime)
            self.assertEqual(self.client.async_write_report.await_count, int(stage == "save"))
        self.assertFalse(self.hass.bus.events)

    async def test_initial_and_paged_data_share_allowlist_room_map_and_voice_evidence(self):
        payload = inventory(251)
        self.entities["light.reader"] = SimpleNamespace(area_id="a", device_id="unit")
        self.devices["unit"] = SimpleNamespace(area_id="b")
        self.states["light.reader"] = SimpleNamespace(
            state="off", attributes={"friendly_name": "Reading lamp", "private": "do-not-export"},
        )
        for index in (0, 250):
            payload["endpoints"][index].update(
                entity_id="light.reader", manufacturer="Home Assistant", display_categories=["LIGHT"],
                appliance_types=["LIGHT"], capabilities=["Alexa.PowerController"], ha={"name": "do-not-export"},
            )
            group = payload["groups"][index]
            group.update(member_count=2, child_group_count=0)
            payload["members"].insert(index, {
                "group_id_masked": group["group_id_masked"], "member_id_masked": panel.stable_mask("speaker"),
                "member_name": "Voice assistant", "display_categories": ["ALEXA_VOICE_ENABLED"],
                "member_id": "raw-speaker", "device_type": "do-not-export",
            })
        payload["counts"]["members"] += 2
        payload["members"][1].update(member_name="Echo", display_categories=["LIGHT"])
        self.path.write_text(json.dumps(payload), encoding="utf-8")
        initial = (await self.get())["reports"]["inventory"]
        self.assertEqual(initial["revision"], panel.revision(payload))
        self.assertFalse(initial["data"]["members"][1]["voice_enabled"])
        for page in (0, 1):
            body = await self.get(inventory_page=str(page), file=self.path.name, revision=initial["revision"])
            data = body["data"]
            if not page:
                self.assertEqual(initial["data"], data)
            for text in ("raw-", "do-not-export"):
                self.assertNotIn(text, json.dumps(data))
            endpoint = data["endpoints"][0]
            self.assertEqual(endpoint["display_categories"], ["LIGHT"])
            self.assertEqual(endpoint["appliance_types"], ["LIGHT"])
            self.assertEqual(endpoint["capabilities"], ["Alexa.PowerController"])
            self.assertEqual(endpoint["ha"], {
                "name": "Reading lamp", "domain": "light", "device_class": None, "status": "found",
                "area": "Workroom", "area_source": "entity_area", "desired_room": "Library",
            })
            member = data["members"][0]
            self.assertEqual(member["group_id_masked"], data["groups"][0]["group_id_masked"])
            self.assertTrue(member["voice_enabled"])
            self.assertEqual(member["member_name"], "Voice assistant")
        self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")), payload)

    async def test_only_exact_ha_links_are_enriched_and_area_falls_back_to_device(self):
        payload = inventory(5)
        for row, eid in zip(payload["endpoints"], (
            "cover.shade", "switch.relay", "light.reader", "invalid value", "cover.shade"
        )):
            row.update(entity_id=eid, manufacturer="Home Assistant")
        payload["endpoints"][-1]["manufacturer"] = "Example external device"
        self.entities["cover.shade"] = SimpleNamespace(device_id="shade")
        self.devices["shade"] = SimpleNamespace(area_id="b")
        self.states["cover.shade"] = SimpleNamespace(state="unavailable", attributes={"device_class": "shutter"})
        self.entities["switch.relay"] = SimpleNamespace(name="Relay")
        self.path.write_text(json.dumps(payload), encoding="utf-8")
        data = (await self.get())["reports"]["inventory"]["data"]
        shade, relay, missing, invalid, external = [row["ha"] for row in data["endpoints"]]
        self.assertEqual((shade["area"], shade["area_source"], shade["desired_room"]), ("Study", "device_area", "Study"))
        self.assertEqual((shade["device_class"], shade["status"]), ("shutter", "unavailable"))
        self.assertEqual((relay["name"], relay["status"]), ("Relay", "unavailable"))
        self.assertEqual(missing["status"], "missing")
        self.assertEqual(invalid, {"status": "unknown"})
        self.assertEqual(external, {"status": "unlinked"})

    async def test_non_admin_does_not_read_amp_or_registry_data(self):
        self.request["hass_user"].is_admin = False
        with self.assertRaises(panel.Unauthorized):
            await self.get()
        self.entries.assert_not_called()
