"""Offline tests for the explicit HA state controller. No live services."""
import asyncio
import importlib
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import AsyncMock, Mock, patch

import yaml
from jinja2.nativetypes import NativeEnvironment

from test_master_control_ha import MASTER, POWER, FEATURE, bridge, fa, policy

schemas = importlib.import_module("alexa_surface_manager.service_schemas")
registry = importlib.import_module("homeassistant.helpers.entity_registry")
CCT = ["brightness", "color_temperature"]


def plan(platform="tuya", **options):
    return fa._master_feature_create_plan_report(
        name="Fixture", master_entity=MASTER, power_entity=POWER, feature_entity=FEATURE,
        area="", supported_features=CCT, inferred_supported_features=CCT + ["color"],
        entity_exists={}, package_path="packages/example.yaml", yaml_path="alexa.yaml",
        semantic_policy_path="semantic_devices.yaml", display_category="LIGHT",
        ha_state=True, feature_platform=platform, **options)["rows"][0]


class StatePlan(unittest.TestCase):
    def test_generated_level_leaves_missing_feedback_unknown(self):
        for platform in ("matter", "tuya"):
            snippet = plan(platform)["snippets"]["package_yaml"]
            light = yaml.safe_load(snippet)["template"][0]["light"][0]
            template = NativeEnvironment().from_string(light["level"])
            for level in (None, 1, 123, 255):
                with self.subTest(platform=platform, brightness=level):
                    result = template.render(state_attr=lambda entity, key: level if
                                             (entity, key) == (FEATURE, "brightness") else -1)
                    self.assertEqual(result, level)

    def test_explicit_cct_overrides_color_and_survives_policy_render(self):
        for platform in ("tuya", "mqtt", "zha", "matter"):
            row = plan(platform)
            self.assertEqual(row["template_type"], "ha_state")
            self.assertTrue(row["ha_state"])
            self.assertFalse(row["required_scripts"])
            self.assertEqual(row["supported_features"], CCT)
            snippet = row["snippets"]["package_yaml"]
            self.assertNotIn("set_rgb", snippet)
            self.assertNotIn("set_hs", snippet)
            self.assertNotIn("script.", snippet)
            binding = yaml.safe_load(row["snippets"]["semantic_policy_yaml"])
            model = bridge.declared_binding(binding, MASTER, POWER, FEATURE)
            self.assertEqual(model["ha_state_platform"], platform)
            rendered = fa._render_semantic_policy_report({"rows": [model]})
            self.assertIn("ha_state_platform", str(rendered))

    def test_staged_cct_binding_leaves_existing_matter_binding_independent(self):
        devices = yaml.safe_load(plan()["snippets"]["semantic_policy_yaml"])["semantic_devices"]
        cct, = devices.values()
        cct["unique_id"] = "existing_fixture_uid"
        other = ("light.other_master", "switch.other_relay", "light.other_bulb")
        mixed = {"semantic_devices": {"other": {
            "master_entity": other[0], "power_entities": [other[1]],
            "feature_entities": [other[2]], "supported_features": ["brightness", "color"],
            "unique_id": "existing_other_uid",
        }, **devices}}
        policy_copy = yaml.safe_load(yaml.safe_dump(mixed))
        target = bridge.declared_binding(policy_copy, MASTER, POWER, FEATURE)
        self.assertEqual(target["unique_id"], "existing_fixture_uid")
        self.assertEqual(target["ha_state_platform"], "tuya")
        self.assertEqual(target["supported_features"], CCT)
        prior = bridge.declared_binding(policy_copy, *other)
        self.assertEqual(prior["unique_id"], "existing_other_uid")
        self.assertNotIn("ha_state_platform", prior)
        with self.assertRaisesRegex(ValueError, "master_binding_mismatch"):
            bridge.declared_binding(policy_copy, MASTER, other[1], FEATURE)

    def test_invalid_or_ambiguous_controller_never_produces_actions(self):
        for row in [plan(p) for p in ("", "template", "group")] + [plan(verified_matter=True)]:
            self.assertEqual(row["status"], "blocked")
            self.assertEqual(row["snippets"], {})
            self.assertEqual(row["suggested_actions"], [])
        for bad in (None, "", "template", "group", [], "not a platform"):
            with self.assertRaisesRegex(ValueError, "invalid_semantic_policy"):
                bridge.declared_binding(policy(ha_state_platform=bad), MASTER, POWER, FEATURE)

    def test_preserve_exact_kelvin_state_and_both_slider_endpoints(self):
        light = yaml.safe_load(plan()["snippets"]["package_yaml"])["template"][0]["light"][0]
        self.assertFalse({"temperature", "min_mireds", "max_mireds"}.intersection(light))
        attrs = dict(min_color_temp_kelvin=2000, max_color_temp_kelvin=6500, color_mode="color_temp")
        env = NativeEnvironment()

        def render(key):
            return env.from_string(light[key]).render(state_attr=lambda _, name: attrs.get(name))

        self.assertEqual((render("min_kelvin"), render("max_kelvin")), (2000, 6500))
        for value in (2000, 2700, 4321, 6500):
            attrs["color_temp_kelvin"] = value
            self.assertEqual(render("temperature_kelvin"), value)
        attrs["color_mode"] = "hs"
        self.assertIsNone(render("temperature_kelvin"))
        attrs.clear()
        self.assertIsNone(render("temperature_kelvin"))
        self.assertEqual((render("min_kelvin"), render("max_kelvin")), (1801, 6535))

    def test_kelvin_and_legacy_mired_inputs(self):
        snippet = yaml.safe_load(plan()["snippets"]["package_yaml"])
        action = snippet["template"][0]["light"][0]["set_temperature"][0]
        self.assertEqual(action["service"], "alexa_surface_manager.control_master_light")
        temp = NativeEnvironment().from_string(action["data"]["color_temp_kelvin"])
        limits = {"min_color_temp_kelvin": 2000, "max_color_temp_kelvin": 6500}
        temp.globals["state_attr"] = lambda _, key: limits[key]
        self.assertEqual(temp.render(color_temp=250), 4000)
        self.assertEqual(temp.render(color_temp_kelvin=2700, color_temp=250), 2700)
        self.assertEqual(temp.render(color_temp=143), 6500)
        self.assertEqual(temp.render(color_temp=600), 2000)

    def test_white_presets_follow_current_bulb_limits_without_implicit_defaults(self):
        light = yaml.safe_load(plan()["snippets"]["package_yaml"])["template"][0]["light"][0]
        temp = NativeEnvironment().from_string(light["set_temperature"][0]["data"]["color_temp_kelvin"])
        attrs = {}

        def state_attr(entity, key):
            self.assertEqual(entity, FEATURE)
            return attrs.get(key)

        for low, high in ((2000, 6500), (2700, 4500), (3500, 3500), (1800, 8000)):
            attrs.update(min_color_temp_kelvin=low, max_color_temp_kelvin=high)
            for value in (1500, low, 4321, high, 7000):
                self.assertEqual(temp.render(state_attr=state_attr, color_temp_kelvin=value),
                                 min(high, max(low, value)))
            for invalid in (0, -1, True, 4000.5):
                self.assertEqual(temp.render(state_attr=state_attr, color_temp_kelvin=invalid), invalid)
        for low, high in ((None, None), (0, 5000), (7000, 2000), (None, 4500), (2000, "bad")):
            attrs.update(min_color_temp_kelvin=low, max_color_temp_kelvin=high)
            self.assertEqual(temp.render(state_attr=state_attr, color_temp_kelvin=7100), 7100)


class StateControl(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.entry = NS(platform="tuya", unique_id="fixture", disabled_by=None)
        reg = NS(async_get=lambda entity: self.entry if entity == FEATURE else None)
        stub = patch.object(registry, "async_get", return_value=reg)
        stub.start()
        self.addCleanup(stub.stop)
        self.states = {
            POWER: NS(state="off", attributes={}, last_changed=1, last_reported=1),
            MASTER: NS(state="off", attributes={}),
            FEATURE: NS(state="unavailable", last_reported=1, last_changed=1,
                        attributes={"supported_color_modes": ["color_temp", "hs"],
                                    "min_color_temp_kelvin": 2000, "max_color_temp_kelvin": 6500}),
        }
        self.bulb = self.states[FEATURE]
        self.power = self.states[POWER]
        self.calls = []
        self.controller = bridge.MasterController(readiness_timeout=.15, state_timeout=.12,
                                                  read_timeout=.12, feedback_timeout=.15)
        self.hass = NS(config=NS(config_dir=folder.name), states=NS(get=self.states.get),
                       bus=NS(async_fire=Mock()), async_add_executor_job=AsyncMock(side_effect=lambda fn: fn()),
                       data={fa.DOMAIN: {"output_dir": "fixture", "master_controller": self.controller}},
                       services=NS(async_call=AsyncMock(side_effect=self.command)))
        directory = Path(folder.name) / fa.DEFAULT_OUTPUT_DIR
        directory.mkdir()
        self.path = directory / "semantic_devices.yaml"
        snippets = plan()["snippets"]
        self.path.write_text(snippets["semantic_policy_yaml"], encoding="utf-8")
        self.light = yaml.safe_load(snippets["package_yaml"])["template"][0]["light"][0]
        self.reconnect = True
        self.feedback = True

    def publish(self, state, **attrs):
        self.bulb.state = state
        self.bulb.last_reported += 10
        self.bulb.attributes.update(attrs)

    async def command(self, domain, service, data, *, blocking, context):
        self.assertTrue(blocking)
        self.assertEqual(context, "fixture")
        self.calls.append((domain, service, data))
        state = "on" if service == "turn_on" else "off"
        if data["entity_id"] == POWER:
            self.power.state = state
            self.power.last_changed += 1
            if self.reconnect and state == "on":
                asyncio.get_running_loop().call_later(.01, self.publish, "off")
        elif self.feedback:
            self.publish(state, color_mode="color_temp", **data)

    async def send(self, operation="turn_on", **args):
        data = schemas.CONTROL_MASTER_LIGHT_SCHEMA(dict(master_entity=MASTER, power_entity=POWER,
            feature_entity=FEATURE, operation=operation, **{"execute": True, "confirm": True, **args}))
        await bridge.handle_control_master_light(self.hass, NS(data=data, context="fixture"))
        return self.hass.bus.async_fire.call_args.args[1]

    async def test_real_generated_action_with_delayed_reconnect_and_off(self):
        action = self.light["set_temperature"][0]["data"]
        env = NativeEnvironment()
        env.globals["state_attr"] = lambda entity, key: self.states[entity].attributes.get(key)
        data = {k: env.from_string(v).render(color_temp=250, brightness=20) if isinstance(v, str) else v
                for k, v in action.items()}
        await bridge.handle_control_master_light(self.hass, NS(
            data=schemas.CONTROL_MASTER_LIGHT_SCHEMA(data), context="fixture"))
        event = self.hass.bus.async_fire.call_args.args[1]
        self.assertEqual((event["feedback"], event["status"]), ("ha_state", "on"))
        self.assertEqual(self.calls, [
            ("switch", "turn_on", {"entity_id": POWER}),
            ("light", "turn_on", {"entity_id": FEATURE, "brightness": 20, "color_temp_kelvin": 4000})])
        self.assertEqual((await self.send("turn_off"))["status"], "off")
        self.assertEqual([x[0] for x in self.calls[-2:]], ["light", "switch"])
        self.assertEqual(self.power.state, "off")

    async def test_preview_confirmation_policy_limits_and_registration(self):
        self.assertEqual((await self.send(execute=False))["status"], "preview")
        for args in ({"confirm": False}, {"rgb_color": [0, 0, 255]}, {"hs_color": [1, 50]},
                     {"color_temp_kelvin": 1500}):
            with self.assertRaises(bridge.HomeAssistantError):
                await self.send(**args)
        for field, value in (("platform", "mqtt"), ("disabled_by", "user"), ("unique_id", "")):
            with patch.object(self.entry, field, value), self.assertRaises(bridge.HomeAssistantError):
                await self.send()
        self.assertFalse(self.calls)

    async def test_no_relay_no_command(self):
        self.power.state = "unavailable"
        with self.assertRaisesRegex(bridge.HomeAssistantError, "power_unavailable"):
            await self.send()
        self.assertEqual(self.calls, [])

    async def test_unreliable_relay_never_authorizes_power_or_bulb_on(self):
        self.publish("off")
        for flag in ("restored", "assumed_state"):
            for power in ("on", "off"):
                with self.subTest(flag=flag, power=power):
                    self.power.state = power
                    self.power.attributes = {flag: True}
                    with self.assertRaisesRegex(bridge.HomeAssistantError, "power_unavailable"):
                        await self.send()
        self.assertEqual(self.calls, [])

    async def test_restored_bulb_cannot_confirm_readiness_or_a_command(self):
        self.power.state = "on"
        self.publish("off", restored=True)
        with self.assertRaisesRegex(bridge.HomeAssistantError, "readiness_timeout"):
            await self.send()
        self.assertEqual(self.calls, [])
        self.publish("off", restored=False)
        self.feedback = False
        asyncio.get_running_loop().call_later(.01, lambda: self.publish("on", restored=True))
        with self.assertRaisesRegex(bridge.HomeAssistantError, "ha_feedback_timeout"):
            await self.send()
        self.assertEqual(len(self.calls), 1)

    async def test_restored_bulb_still_allows_power_cut(self):
        self.power.state = "on"
        self.publish("on", restored=True)
        self.assertEqual((await self.send("turn_off"))["status"], "power_only_off")
        self.assertEqual(self.calls, [("switch", "turn_off", {"entity_id": POWER})])

    async def test_fresh_bulb_estimate_still_counts_as_ha_feedback(self):
        self.power.state = "on"
        self.publish("off", assumed_state=True)
        event = await self.send()
        self.assertEqual((event["feedback"], event["status"]), ("ha_state", "on"))
        self.assertEqual(len(self.calls), 1)

    async def test_stale_cache_and_missing_reconnect_never_send_to_bulb(self):
        self.reconnect = False
        self.bulb.state = "on"
        with self.assertRaisesRegex(bridge.HomeAssistantError, "readiness_timeout"):
            await self.send()
        self.bulb.state = "unavailable"
        with self.assertRaisesRegex(bridge.HomeAssistantError, "readiness_timeout"):
            await self.send()
        self.assertEqual([x[0] for x in self.calls], ["switch"])

    async def test_matching_old_report_and_wrong_new_report_are_not_success(self):
        self.power.state = "on"
        self.publish("on", brightness=30)
        self.feedback = False
        with self.assertRaisesRegex(bridge.HomeAssistantError, "ha_feedback_timeout"):
            await self.send(brightness=30)
        asyncio.get_running_loop().call_later(.01, self.publish, "on")
        with self.assertRaisesRegex(bridge.HomeAssistantError, "ha_feedback_timeout"):
            await self.send(brightness=80)
        self.assertEqual(len(self.calls), 2)

    async def test_newer_off_supersedes_reconnect(self):
        self.reconnect = False
        old = asyncio.create_task(self.send(brightness=2))
        await asyncio.sleep(.02)
        off = await self.send("turn_off")
        self.assertEqual((await old)["status"], "superseded")
        self.assertEqual(off["status"], "power_only_off")
        self.assertEqual([x[:2] for x in self.calls], [("switch", "turn_on"), ("switch", "turn_off")])

    async def test_delayed_report_must_confirm_temperature_and_brightness_together(self):
        self.power.state = "on"
        self.publish("off")
        self.feedback = False

        def partial():
            self.publish("on", color_mode="color_temp", brightness=30, color_temp_kelvin=2700)

        def complete():
            self.publish("on", brightness=80, color_temp_kelvin=2700)

        loop = asyncio.get_running_loop()
        loop.call_later(.01, partial)
        loop.call_later(.06, complete)
        self.assertEqual((await self.send(brightness=80, color_temp_kelvin=2700))["status"], "on")
        self.assertEqual(self.bulb.attributes["brightness"], 80)
        self.assertEqual(len(self.calls), 1)

    async def test_rgb_when_authorized_and_native_hs_feedback(self):
        self.power.state = "on"
        self.publish("off")
        self.path.write_text(yaml.safe_dump(policy(ha_state_platform="tuya")), encoding="utf-8")
        self.feedback = False

        def report():
            self.publish("on", color_mode="hs", hs_color=[120, 100])

        asyncio.get_running_loop().call_later(.01, report)
        self.assertEqual((await self.send(rgb_color=[0, 255, 0]))["status"], "on")
        self.assertEqual(len(self.calls), 1)

    async def test_new_identity_or_incompatible_capability_on_reconnect_stops_command(self):
        for change in ("identity", "capability"):
            with self.subTest(change=change):
                self.entry.unique_id = "fixture"
                self.power.state = "off"
                self.bulb.state = "unavailable"
                self.bulb.attributes["supported_color_modes"] = ["color_temp"]

                def update():
                    if change == "identity":
                        self.entry.unique_id = "replacement"
                    else:
                        self.bulb.attributes["supported_color_modes"] = ["onoff"]

                asyncio.get_running_loop().call_later(.005, update)
                with self.assertRaises(bridge.HomeAssistantError):
                    await self.send(color_temp_kelvin=3000)
        self.assertEqual([x[0] for x in self.calls], ["switch", "switch"])

    async def test_unconfirmed_off_still_cuts_power(self):
        self.power.state = "on"
        self.publish("on")
        self.feedback = False
        event = await self.send("turn_off")
        self.assertEqual(event["status"], "power_only_off")
        self.assertEqual(event["warnings"][0]["code"], "bulb_off_unconfirmed")
        self.assertEqual(self.power.state, "off")
