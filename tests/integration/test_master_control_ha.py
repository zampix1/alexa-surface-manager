"""Exercise the real HA boundary using local HA stubs and synthetic devices."""

import ast
import asyncio
import copy
import importlib
import tempfile
import threading
import unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import AsyncMock, Mock, patch

from jinja2.nativetypes import NativeEnvironment
import yaml

from asm_test_paths import COMPONENT
from test_c3_confirm_gating import fa

bridge = importlib.import_module("alexa_surface_manager.master_control_ha")
MASTER, POWER, FEATURE = "light.fixture_master", "switch.fixture_power", "light.fixture_bulb"


def policy(**changes):
    binding = {"master_entity": MASTER, "power_entities": [POWER], "feature_entities": [FEATURE],
               "supported_features": ["brightness", "color", "color_temperature"], **changes}
    return {"semantic_devices": {"fixture": binding}}


def resolved_port(**changes):
    entity = NS(**{"platform": "matter", "config_entry_id": "fixture-entry",
                   "device_id": "fixture-device", "unique_id": "fixture-light", "disabled_by": None,
                   **changes})
    registry = NS(async_get=lambda entity_id: entity if entity_id == FEATURE else None)
    # No Matter server or integration objects are available to the controller.
    hass = NS(states=NS(get=lambda entity_id: NS(
        state="on", attributes={"supported_color_modes": ["hs", "color_temp"]}, last_changed=1, last_reported=2)),
        services=NS(async_call=AsyncMock()))
    er = importlib.import_module("homeassistant.helpers.entity_registry")
    with patch.object(er, "async_get", return_value=registry):
        port = bridge.HAStatePort(hass, "fixture-context", FEATURE, "matter")
    return port, entity, hass


class MasterBindingTest(unittest.TestCase):
    def test_integration_uses_public_ha_surfaces_for_matter_and_alexa(self):
        forbidden = ("homeassistant.components.matter", "homeassistant.components.alexa", "matter_server")
        for path in COMPONENT.rglob("*.py"):
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    imports = [name.name for name in node.names]
                elif isinstance(node, ast.ImportFrom):
                    imports = [f"{node.module}.{name.name}" for name in node.names]
                else:
                    imports = []
                for name in imports:
                    if any(name == prefix or name.startswith(prefix + ".") for prefix in forbidden):
                        self.fail(f"{path.name}:{node.lineno} imports {name}")
                if isinstance(node, ast.Attribute) and node.attr in {
                    "matter_client", "_signal_event", "update_attribute", "async_send_add_or_update_message",
                }:
                    self.fail(f"{path.name}:{node.lineno} uses {node.attr}")

    def test_bad_sibling_blocks_control_even_with_one_valid_binding(self):
        data = policy()
        data["semantic_devices"]["bad"] = "invalid"
        with self.assertRaisesRegex(ValueError, "invalid_semantic_policy"):
            bridge.declared_binding(data, MASTER, POWER, FEATURE)

    def test_matter_relay_cannot_confirm_power_with_restored_or_estimated_state(self):
        port, _, hass = resolved_port()
        for flag in ("restored", "assumed_state"):
            with self.subTest(flag=flag):
                hass.states.get = lambda entity: NS(state="on", attributes={flag: True})
                self.assertEqual(port.state(POWER)["state"], "unknown")

    def test_only_exact_declared_pair_is_accepted(self):
        self.assertEqual(bridge.declared_binding(policy(), MASTER, POWER, FEATURE)["master_entity"], MASTER)
        for data in (policy(power_entities=[POWER, "switch.fixture_extra"]),
                     policy(feature_entities=["light.fixture_other"]), {},
                     policy(master_entity="light.fixture_other")):
            with self.subTest(data=data), self.assertRaises(ValueError):
                bridge.declared_binding(data, MASTER, POWER, FEATURE)

    def test_duplicate_master_entries_are_rejected_even_if_identical(self):
        data = policy()
        data["semantic_devices"]["duplicate"] = copy.deepcopy(data["semantic_devices"]["fixture"])
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            bridge.declared_binding(data, MASTER, POWER, FEATURE)

    def test_resolver_rejects_ambiguous_disabled_or_wrong_platform(self):
        for values in ({"unique_id": ""}, {"config_entry_id": None}, {"device_id": None},
                       {"disabled_by": "user"}, {"platform": "template"}, {"platform": "mqtt"}):
            with self.subTest(values=values), self.assertRaises(bridge.MasterBoundaryError):
                resolved_port(**values)


class MasterMatterPortTest(unittest.IsolatedAsyncioTestCase):
    async def test_only_ha_reports_are_consulted_for_matter(self):
        port, _, hass = resolved_port()
        self.assertEqual(port.state(FEATURE), {
            "state": "on", "attributes": {"supported_color_modes": ["hs", "color_temp"]},
            "reported": 2, "changed": 1})
        self.assertFalse(hasattr(port, "read"))
        hass.services.async_call.assert_not_called()

    async def test_disabled_or_replaced_entity_cannot_receive_command(self):
        for field in ("unique_id", "device_id", "config_entry_id", "platform", "disabled_by"):
            port, entry, hass = resolved_port()
            setattr(entry, field, "other")
            with self.subTest(field=field), self.assertRaises(bridge.MasterBoundaryError):
                await port.call("light", "turn_on", {"entity_id": FEATURE})
            hass.services.async_call.assert_not_called()

    async def test_changed_device_cannot_confirm_a_command(self):
        port, entry, _ = resolved_port()
        entry.device_id = "other"
        with self.assertRaises(bridge.MasterBoundaryError):
            port.state(FEATURE)

    async def test_independent_power_cut_remains_possible_when_bulb_disappears(self):
        port, entry, hass = resolved_port()
        entry.disabled_by = "user"
        await port.call("switch", "turn_off", {"entity_id": POWER})
        hass.services.async_call.assert_awaited_once_with("switch", "turn_off", {"entity_id": POWER},
                                                         blocking=True, context="fixture-context")

    async def test_matter_white_to_saturated_color_sends_one_equivalent_xy_action(self):
        for request in ({"rgb_color": [0, 0, 255]}, {"hs_color": [240, 100]}):
            with self.subTest(request=request):
                port, _, hass = resolved_port()
                state = hass.states.get(FEATURE)
                state.attributes.update(color_mode="color_temp", supported_color_modes=["color_temp", "hs", "xy"])
                hass.states.get = lambda _: state
                data = {"entity_id": FEATURE, "brightness": 80, **request}
                conversions = NS(color_RGB_to_hs=lambda *_: (240, 100),
                                 color_hs_to_xy=lambda *_: (.136, .04),
                                 color_xy_to_hs=lambda *_: (242.588, 100))
                with patch.dict("sys.modules", {"homeassistant.util.color": conversions}):
                    await port.call("light", "turn_on", data)
                hass.services.async_call.assert_awaited_once_with(
                    "light", "turn_on", {"entity_id": FEATURE, "brightness": 80, "xy_color": (.136, .04)},
                    blocking=True, context="fixture-context")
                self.assertEqual(data, {"entity_id": FEATURE, "brightness": 80, **request})

    async def test_xy_conversion_is_limited_to_equivalent_matter_transitions(self):
        for case in ("lossy", "other_platform", "already_color", "no_xy", "low_saturation", "black"):
            with self.subTest(case=case):
                port, entry, hass = resolved_port()
                state = hass.states.get(FEATURE)
                modes = ["hs", "color_temp"] if case == "no_xy" else ["color_temp", "hs", "xy"]
                state.attributes.update(color_mode="hs" if case == "already_color" else "color_temp",
                                        supported_color_modes=modes)
                hass.states.get = lambda _: state
                if case == "other_platform":
                    entry.platform = port.platform = "fixture"
                    port.identity = port._identity()
                payload = {"hs_color": [240, 60 if case == "low_saturation" else 100]}
                if case == "black":
                    payload = {"rgb_color": [0, 0, 0]}
                data = {"entity_id": FEATURE, **payload}
                conversions = NS(color_RGB_to_hs=lambda *_: (0, 0), color_hs_to_xy=lambda *_: (.136, .04),
                                 color_xy_to_hs=lambda *_: (220 if case == "lossy" else 240, 100))
                with patch.dict("sys.modules", {"homeassistant.util.color": conversions}):
                    await port.call("light", "turn_on", data)
                hass.services.async_call.assert_awaited_once_with(
                    "light", "turn_on", {"entity_id": FEATURE, **payload}, blocking=True, context="fixture-context")

    async def test_cct_only_device_cannot_receive_hs_command(self):
        port, _, hass = resolved_port()
        hass.states.get = lambda entity_id: NS(state="on", attributes={"supported_color_modes": ["color_temp"]},
                                                last_changed=1, last_reported=2)
        with self.assertRaisesRegex(bridge.MasterBoundaryError, "unsupported_light_feature"):
            await port.call("light", "turn_on", {"entity_id": FEATURE, "hs_color": [0, 100]})
        hass.services.async_call.assert_not_called()

    async def test_restored_or_absent_bulb_is_not_observable(self):
        for raw in (None, NS(state="on", attributes={"restored": True})):
            port, _, hass = resolved_port()
            hass.states.get = lambda entity_id: raw
            self.assertEqual(port.state(FEATURE), {"state": "unknown", "attributes": {}})
            hass.services.async_call.assert_not_called()

    async def test_action_preserves_context_and_propagates_failure(self):
        port, _, hass = resolved_port()
        hass.services.async_call.side_effect = RuntimeError("fixture failure")
        with self.assertRaises(RuntimeError):
            await port.call("light", "turn_on", {"entity_id": FEATURE})
        hass.services.async_call.assert_awaited_once_with("light", "turn_on", {"entity_id": FEATURE},
                                                      blocking=True, context="fixture-context")


class MasterControlHandlerTest(unittest.IsolatedAsyncioTestCase):
    def make(self, **changes):
        data = {"master_entity": MASTER, "power_entity": POWER, "feature_entity": FEATURE,
                "operation": "turn_on", "execute": True, "confirm": True, **changes}
        hass = NS(data={}, bus=NS(async_fire=Mock()), states=NS(get=lambda entity: NS(state="on")))
        return hass, NS(data=data, context="fixture-context")

    async def delayed_policy(self, hass, first):
        """Hold the first read until later requests have finished."""
        waiting, release = asyncio.Event(), asyncio.Event()

        async def read(_hass, data):
            if not waiting.is_set():
                waiting.set()
                await release.wait()
            return {"supported_features": []}

        self.enterContext(patch.object(bridge, "_binding_from_policy", new=read))
        self.enterContext(patch.object(bridge, "HAStatePort", return_value="fixture-port"))
        controller = NS(control=AsyncMock(side_effect=lambda *args: {"status": args[3].removeprefix("turn_")}))
        hass.data[fa.DOMAIN] = {"master_controller": controller}
        task = asyncio.create_task(bridge.handle_control_master_light(hass, first))
        self.addCleanup(release.set)
        await asyncio.wait_for(waiting.wait(), 1)
        return task, release, controller.control

    async def test_delayed_on_cannot_restart_a_pair_after_newer_off(self):
        hass, on = self.make()
        task, release, control = await self.delayed_policy(hass, on)
        _, off = self.make(operation="turn_off")
        await asyncio.wait_for(bridge.handle_control_master_light(hass, off), 1)
        release.set()
        await task
        control.assert_awaited_once_with(MASTER, POWER, FEATURE, "turn_off", {}, "fixture-port")
        events = [entry.args[1] for entry in hass.bus.async_fire.call_args_list]
        self.assertEqual([event["status"] for event in events], ["off", "superseded"])
        self.assertFalse(events[-1]["readiness_verified"])
        self.assertEqual(hass.data[fa.DOMAIN]["last_master_outcomes"][MASTER], {"status": "off"})
        self.assertNotIn("_master_requests", hass.data[fa.DOMAIN])

    async def test_preview_invalid_action_and_different_pair_do_not_supersede_pending_request(self):
        hass, first = self.make()
        task, release, control = await self.delayed_policy(hass, first)
        _, preview = self.make(operation="turn_off", execute=False)
        await bridge.handle_control_master_light(hass, preview)
        _, rejected = self.make(hs_color=[10, 90])
        with self.assertRaisesRegex(bridge.HomeAssistantError, "feature_not_declared_in_binding"):
            await bridge.handle_control_master_light(hass, rejected)
        _, other = self.make(master_entity="light.other_master", power_entity="switch.other_relay",
                             feature_entity="light.other_bulb", operation="turn_off")
        await bridge.handle_control_master_light(hass, other)
        release.set()
        await task
        self.assertEqual([call.args[0] for call in control.await_args_list], ["light.other_master", MASTER])
        events = [entry.args[1] for entry in hass.bus.async_fire.call_args_list]
        self.assertEqual([event["status"] for event in events], ["preview", "failed", "off", "on"])
        self.assertNotIn("_master_requests", hass.data[fa.DOMAIN])

    async def test_cancelled_policy_read_releases_pair(self):
        hass, first = self.make()
        task, _, control = await self.delayed_policy(hass, first)
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task
        control.assert_not_awaited()
        self.assertNotIn("_master_requests", hass.data[fa.DOMAIN])

    async def test_new_off_can_interrupt_feedback_for_an_accepted_on(self):
        hass, on = self.make()
        _, off = self.make(operation="turn_off")
        waiting = asyncio.Event()
        commands = []
        states = {POWER: {"state": "on", "changed": 1}, FEATURE: {"state": "off", "reported": 2}}

        async def send(domain, service, data):
            commands.append((domain, service))
            if service == "turn_off":
                states[data["entity_id"]] = {"state": "off", "reported": 3, "changed": 3}

        async def sleep(_delay):
            waiting.set()
            await asyncio.sleep(0)

        controller = bridge.MasterController(sleep=sleep)
        hass.data[fa.DOMAIN] = {"master_controller": controller}
        port = NS(state=states.get, call=send)
        with patch.object(bridge, "_binding_from_policy", new=AsyncMock(return_value={"supported_features": []})), \
                patch.object(bridge, "HAStatePort", return_value=port):
            first = asyncio.create_task(bridge.handle_control_master_light(hass, on))
            await asyncio.wait_for(waiting.wait(), 1)
            await asyncio.wait_for(bridge.handle_control_master_light(hass, off), 1)
            await first
        self.assertEqual(commands, [("light", "turn_on"), ("light", "turn_off"), ("switch", "turn_off")])
        events = [entry.args[1] for entry in hass.bus.async_fire.call_args_list]
        self.assertEqual([event["status"] for event in events], ["superseded", "off"])
        self.assertEqual(hass.data[fa.DOMAIN]["last_master_outcomes"][MASTER]["status"], "off")
        self.assertNotIn("_master_requests", hass.data[fa.DOMAIN])

    async def test_replacement_during_policy_read_stops_previous_light_command(self):
        hass, first = self.make()
        task, release, control = await self.delayed_policy(hass, first)
        # YAML and a config entry can take turns owning the same runtime.
        hass.data[fa.DOMAIN][fa.DATA_CLIENT] = object()
        release.set()
        await task
        control.assert_not_awaited()
        self.assertEqual(hass.bus.async_fire.call_args.args[1]["status"], "superseded")

    async def test_unload_during_reconnect_cannot_send_delayed_bulb_action(self):
        hass, on = self.make()
        states = {POWER: {"state": "on", "changed": 2}, FEATURE: {"state": "unavailable"}}
        port = NS(state=states.get, call=AsyncMock(), platform="matter")

        async def reload_while_waiting(delay):
            fa._invalidate_runtime(runtime)
            runtime[fa.DATA_CLIENT] = object()
            states[FEATURE] = {"state": "off", "reported": 3}

        runtime = hass.data[fa.DOMAIN] = {
            "master_controller": bridge.MasterController(sleep=reload_while_waiting),
            fa.DATA_CLIENT: object(),
        }
        with patch.object(bridge, "_binding_from_policy", new=AsyncMock(return_value={"supported_features": []})), \
                patch.object(bridge, "HAStatePort", return_value=port):
            await asyncio.wait_for(bridge.handle_control_master_light(hass, on), 1)
        port.call.assert_not_awaited()
        self.assertEqual(hass.bus.async_fire.call_args.args[1]["status"], "superseded")
        self.assertNotIn("last_master_outcomes", runtime)
        self.assertNotIn("_master_requests", runtime)

    async def test_reloaded_integration_does_not_run_an_old_request(self):
        hass, first = self.make()
        task, release, control = await self.delayed_policy(hass, first)
        previous = hass.data[fa.DOMAIN]
        hass.data[fa.DOMAIN] = {}
        release.set()
        await task
        control.assert_not_awaited()
        self.assertEqual(hass.bus.async_fire.call_args.args[1]["status"], "superseded")
        self.assertNotIn("_master_requests", previous)
        self.assertEqual(hass.data[fa.DOMAIN], {})

    async def test_fixed_policy_resolution_and_read_run_in_executor(self):
        hass, call = self.make(execute=False, confirm=False)
        main_thread = threading.get_ident()
        resolve = bridge.fixed_policy_path
        read = Path.read_text
        observations = []

        def guarded_resolve(*args):
            observations.append(("resolve", threading.get_ident()))
            return resolve(*args)

        def guarded_read(*args, **kwargs):
            observations.append(("read", threading.get_ident()))
            return read(*args, **kwargs)

        with tempfile.TemporaryDirectory() as root:
            hass.config = NS(config_dir=root)
            hass.async_add_executor_job = asyncio.to_thread
            directory = Path(root) / fa.DEFAULT_OUTPUT_DIR
            directory.mkdir()
            (directory / "semantic_devices.yaml").write_text(yaml.safe_dump(policy()), encoding="utf-8")
            with patch.object(bridge, "fixed_policy_path", new=guarded_resolve), \
                    patch.object(Path, "read_text", new=guarded_read):
                result = await bridge._binding_from_policy(hass, call.data)
            self.assertEqual(result["master_entity"], MASTER)
            self.assertEqual([name for name, _ in observations], ["resolve", "read"])
            self.assertTrue(all(thread != main_thread for _, thread in observations))

    async def test_generated_actions_use_generated_policy_and_actual_controller_with_simulated_matter(self):
        schemas = importlib.import_module("alexa_surface_manager.service_schemas")
        snippets = fa._master_feature_create_plan_report(
            name="Fixture", master_entity=MASTER, power_entity=POWER, feature_entity=FEATURE,
            area="", supported_features=["brightness", "color", "color_temperature"],
            inferred_supported_features=[], entity_exists={}, package_path="packages/example.yaml",
            yaml_path="alexa.yaml", semantic_policy_path="semantic_devices.yaml", display_category="LIGHT",
            verified_matter=True, feature_platform="matter",
        )["rows"][0]["snippets"]
        light = yaml.safe_load(snippets["package_yaml"])["template"][0]["light"][0]
        _, entry, hass = resolved_port()
        attrs = {"supported_color_modes": ["hs", "color_temp"]}
        states = {POWER: NS(state="off", attributes={}, last_changed=1, last_reported=1), MASTER: NS(state="off", attributes={}),
                  FEATURE: NS(state="unavailable", attributes=attrs, last_changed=1, last_reported=1)}
        hass.states.get = states.get
        hass.bus = NS(async_fire=Mock())
        hass.data = {fa.DOMAIN: {"output_dir": "fixture"}}
        hass.async_add_executor_job = AsyncMock(side_effect=lambda fn: fn())
        commands = []

        async def command(domain, service, data, *, blocking, context):
            self.assertTrue(blocking)
            self.assertEqual(context, "fixture-context")
            commands.append((domain, service, data))
            target = states[data["entity_id"]]
            target.state = "on" if service == "turn_on" else "off"
            target.last_changed = target.last_reported = 10 * len(commands)
            if data["entity_id"] == POWER and service == "turn_on":
                states[FEATURE].state = "off"
                states[FEATURE].last_reported = target.last_changed + 1
            if "rgb_color" in data:
                attrs.update(color_mode="hs", hs_color=[0, 100], brightness=123)
            if "color_temp_kelvin" in data:
                attrs.update(color_mode="color_temp", color_temp_kelvin=3497)

        hass.services.async_call.side_effect = command
        env = NativeEnvironment()
        env.globals["state_attr"] = lambda entity, key: states[entity].attributes.get(key)
        er = importlib.import_module("homeassistant.helpers.entity_registry")
        registry = NS(async_get=lambda entity: entry if entity == FEATURE else None)
        with tempfile.TemporaryDirectory() as root, patch.object(er, "async_get", return_value=registry):
            hass.config = NS(config_dir=root)
            directory = Path(root) / fa.DEFAULT_OUTPUT_DIR
            directory.mkdir()
            (directory / "semantic_devices.yaml").write_text(snippets["semantic_policy_yaml"], encoding="utf-8")
            for name, inputs, status in (
                ("set_rgb", {"r": 255, "g": 0, "b": 0, "brightness": 123}, "on"),
                ("set_temperature", {"color_temp_kelvin": 3500, "brightness": None}, "on"),
                ("turn_off", {}, "off"),
            ):
                def render(value):
                    if isinstance(value, list):
                        return [render(item) for item in value]
                    return env.from_string(value).render(**inputs) if isinstance(value, str) else value
                data = schemas.CONTROL_MASTER_LIGHT_SCHEMA({k: render(v) for k, v in light[name][0]["data"].items()})
                await bridge.handle_control_master_light(hass, NS(data=data, context="fixture-context"))
                event = hass.bus.async_fire.call_args.args[1]
                self.assertEqual(event["status"], status)
                self.assertEqual(event["feedback"], "ha_state")
                self.assertFalse(event["refreshed"])
        self.assertEqual(commands, [
            ("switch", "turn_on", {"entity_id": POWER}),
            ("light", "turn_on", {"entity_id": FEATURE, "rgb_color": [255, 0, 0], "brightness": 123}),
            ("light", "turn_on", {"entity_id": FEATURE, "color_temp_kelvin": 3500}),
            ("light", "turn_off", {"entity_id": FEATURE}),
            ("switch", "turn_off", {"entity_id": POWER}),
        ])

    async def test_policy_setup_errors_are_actionable_and_do_not_leak_file_contents(self):
        hass, call = self.make(execute=False, confirm=False)
        with tempfile.TemporaryDirectory() as root, patch.object(bridge, "HAStatePort") as port:
            hass.config = NS(config_dir=root)
            hass.async_add_executor_job = AsyncMock(side_effect=lambda fn: fn())
            directory = Path(root) / fa.DEFAULT_OUTPUT_DIR
            directory.mkdir()
            hass.data[fa.DOMAIN] = {"output_dir": "private_test_directory"}
            target = directory / "semantic_devices.yaml"
            for content, code in (
                (None, "semantic_policy_missing"),
                (b"secret_example: [", "invalid_semantic_policy"),
                (b"\xff", "invalid_semantic_policy"),
            ):
                if content is not None:
                    target.write_bytes(content)
                with self.subTest(code=code), self.assertRaises(bridge.ServiceValidationError) as caught:
                    await bridge.handle_control_master_light(hass, call)
                event = hass.bus.async_fire.call_args.args[1]
                self.assertEqual(event["status"], "failed")
                self.assertFalse(event["execute"])
                self.assertEqual(event["error"], code)
                self.assertIn("semantic_devices.yaml", event["message"])
                self.assertEqual(event["message"], str(caught.exception))
                self.assertNotIn(root, str(event))
                self.assertNotIn("secret_example", str(event))
            port.assert_not_called()

    async def test_non_matter_target_is_rejected_with_guidance_before_control(self):
        er = importlib.import_module("homeassistant.helpers.entity_registry")
        for execute in (True, False):
            hass, call = self.make(execute=execute)
            with self.subTest(execute=execute), patch.object(
                bridge, "_binding_from_policy", new=AsyncMock(return_value={"supported_features": []})
            ), patch.object(er, "async_get", return_value=NS(async_get=lambda _: None)), \
                    patch.object(bridge, "MasterController") as controller:
                with self.assertRaisesRegex(bridge.ServiceValidationError, "Matter"):
                    await bridge.handle_control_master_light(hass, call)
                self.assertEqual(hass.bus.async_fire.call_args.args[1]["error"], "feature_must_be_registered_matter_light")
                controller.assert_not_called()

    async def test_missing_confirmation_is_rejected_before_resolving_or_writing(self):
        hass, call = self.make(confirm=False)
        with patch.object(bridge, "_binding_from_policy", new=AsyncMock()) as binding, \
             patch.object(bridge, "HAStatePort") as port:
            with self.assertRaises(bridge.HomeAssistantError):
                await bridge.handle_control_master_light(hass, call)
            binding.assert_not_awaited()
            port.assert_not_called()

    async def test_preview_never_constructs_or_runs_controller(self):
        hass, call = self.make(execute=False, confirm=False)
        with patch.object(bridge, "_binding_from_policy", new=AsyncMock(return_value={"supported_features": []})), \
             patch.object(bridge, "HAStatePort"), patch.object(bridge, "MasterController") as controller:
            await bridge.handle_control_master_light(hass, call)
            controller.assert_not_called()
        self.assertEqual(hass.bus.async_fire.call_args.args[1]["status"], "preview")

    async def test_undeclared_feature_and_policy_mismatch_never_reach_port(self):
        for binding in ({"supported_features": []}, ValueError("master_binding_mismatch")):
            hass, call = self.make(hs_color=[0, 100])
            resolve = AsyncMock(side_effect=binding) if isinstance(binding, Exception) else AsyncMock(return_value=binding)
            with patch.object(bridge, "_binding_from_policy", new=resolve), patch.object(bridge, "HAStatePort") as port:
                with self.assertRaises(bridge.HomeAssistantError):
                    await bridge.handle_control_master_light(hass, call)
                port.assert_not_called()

    async def test_known_incompatible_modes_and_kelvin_bounds_block_preview_and_execution(self):
        cases = (
            (["onoff"], {"brightness": 80}, "unsupported_light_feature"),
            (["color_temp"], {"rgb_color": [0, 0, 255]}, "unsupported_light_feature"),
            (["color_temp"], {"hs_color": [210, 80]}, "unsupported_light_feature"),
            (["xy"], {"color_temp_kelvin": 3000}, "unsupported_light_feature"),
            (["color_temp"], {"color_temp_kelvin": 1800}, "temperature_out_of_range"),
            (["color_temp"], {"color_temp_kelvin": 6000}, "temperature_out_of_range"),
        )
        declared = {"supported_features": ["brightness", "color", "color_temperature"]}
        for execute in (True, False):
            for modes, payload, expected in cases:
                hass, call = self.make(execute=execute, **payload)
                attrs = {"supported_color_modes": modes, "min_color_temp_kelvin": 2200,
                         "max_color_temp_kelvin": 5000}
                hass.states.get = lambda entity: NS(state="on", attributes=attrs if entity == FEATURE else {})
                with self.subTest(execute=execute, payload=payload), patch.object(
                    bridge, "_binding_from_policy", new=AsyncMock(return_value=declared)
                ), patch.object(bridge, "HAStatePort"), patch.object(bridge, "MasterController") as controller:
                    with self.assertRaises(bridge.ServiceValidationError):
                        await bridge.handle_control_master_light(hass, call)
                    self.assertEqual(hass.bus.async_fire.call_args.args[1]["error"], expected)
                    controller.assert_not_called()

    async def test_preview_accepts_convertible_colors_rounding_and_unknown_capabilities(self):
        cases = (
            (["xy"], {"hs_color": [180, 90], "brightness": 80}),
            (["hs"], {"rgb_color": [255, 0, 0]}),
            (["rgb"], {"hs_color": [0, 100]}),
            (["color_temp"], {"color_temp_kelvin": 6535}),
            ([], {"rgb_color": [255, 0, 0]}),
            (["unknown"], {"hs_color": [0, 100]}),
        )
        declared = {"supported_features": ["brightness", "color", "color_temperature"]}
        for modes, payload in cases:
            hass, call = self.make(execute=False, **payload)
            attrs = {"supported_color_modes": modes, "max_color_temp_kelvin": 6500}
            hass.states.get = lambda entity: NS(state="off", attributes=attrs if entity == FEATURE else {})
            with self.subTest(modes=modes), patch.object(
                bridge, "_binding_from_policy", new=AsyncMock(return_value=declared)
            ), patch.object(bridge, "HAStatePort"), patch.object(bridge, "MasterController") as controller:
                await bridge.handle_control_master_light(hass, call)
                self.assertEqual(hass.bus.async_fire.call_args.args[1]["status"], "preview")
                controller.assert_not_called()

    async def test_singleton_controller_and_outcome_warning_are_preserved(self):
        hass, call = self.make(operation="turn_off")
        outcome = {"status": "power_only_off", "warnings": [{"code": "bulb_off_failed"}],
                   "refreshed": False, "readiness_verified": False}
        controller = NS(control=AsyncMock(return_value=outcome))
        hass.data[fa.DOMAIN] = {"master_controller": controller}
        with patch.object(bridge, "_binding_from_policy", new=AsyncMock(return_value={"supported_features": []})), \
             patch.object(bridge, "HAStatePort", return_value="fixture-port"):
            await bridge.handle_control_master_light(hass, call)
        controller.control.assert_awaited_once_with(MASTER, POWER, FEATURE, "turn_off", {}, "fixture-port")
        self.assertEqual(hass.data[fa.DOMAIN]["last_master_outcomes"][MASTER], outcome)
        self.assertEqual(hass.bus.async_fire.call_args.args[1]["warnings"], outcome["warnings"])

    async def test_sdk_valueerror_does_not_expose_private_identifiers(self):
        hass, call = self.make()
        with patch.object(bridge, "_binding_from_policy", new=AsyncMock(return_value={"supported_features": []})), \
             patch.object(bridge, "HAStatePort", side_effect=ValueError("private_fixture_identifier")):
            with self.assertRaises(bridge.HomeAssistantError) as caught:
                await bridge.handle_control_master_light(hass, call)
        self.assertNotIn("private_fixture_identifier", str(caught.exception))
        self.assertNotIn("private_fixture_identifier", str(hass.bus.async_fire.call_args))
