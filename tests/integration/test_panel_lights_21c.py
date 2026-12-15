"""Composite light wizard with synthetic HA states and no connected devices."""

import json
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock

from test_c3_confirm_gating import DictRegistry, FakeHass, fa
from test_panel_bound_preview import Request, panel
import test_panel_guided_workflow as guided
from test_panel_inventory_pages import PageView


class LightCandidatesApi(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        root = tempfile.TemporaryDirectory()
        self.addCleanup(root.cleanup)
        self.hass = FakeHass(root.name)
        self.hass.data[fa.DOMAIN].update({
            panel.DATA_CLIENT: object(), panel.CONF_OUTPUT_DIR: ".", panel.DATA_PANEL_REGISTERED: True,
        })
        self.request = Request(hass_user=SimpleNamespace(is_admin=True, is_active=True))
        self.request.app = {"hass": self.hass}

    async def test_admin_can_pair_local_components_without_alexa_or_reports(self):
        self.hass._entity_registry = DictRegistry(entities={
            "light.bulb": {"platform": "matter", "device_id": "raw-device"},
            "switch.relay": {"platform": "example", "area_id": "b", "device_id": "raw-device"},
        })
        self.hass._device_registry = DictRegistry(devices={"raw-device": {"area_id": "a"}})
        self.hass._area_registry = DictRegistry(areas={"a": {"name": "Room"}, "b": {"name": "Study"}})

        def state(entity_id, value="off", **attributes):
            return SimpleNamespace(entity_id=entity_id, state=value, attributes=attributes)

        states = {
            "switch": [state("switch.relay", "unavailable"), state("switch.bad/id"), state("sensor.other")],
            "light": [
                state("light.bulb", friendly_name="Bulb", supported_color_modes={"rgb", "color_temp"},
                      unrelated="private", rgb_color=[1, 2, 3]),
                state("light.other", "unknown", friendly_name="Another", supported_color_modes="rgb"),
            ],
            "script": [
                state("script.matter_shelly_master_on"), state("script.matter_shelly_master_off", "unknown"),
                state("script.matter_shelly_master_set_level", "unavailable"), state("script.other"),
            ],
        }
        self.hass.states = SimpleNamespace(async_all=states.__getitem__)
        status, body = await PageView().get(self.request)
        self.assertEqual(status, 200)
        self.assertFalse(body["reports"]["inventory"]["available"])
        candidates = body["light_candidates"]
        self.assertEqual(candidates["lights"], [
            {"entity_id": "light.other", "name": "Another", "area": None, "platform": None,
             "available": False, "color_modes": []},
            {"entity_id": "light.bulb", "name": "Bulb", "area": "Room", "platform": "matter",
             "available": True, "color_modes": ["color_temp", "rgb"]},
        ])
        self.assertEqual(candidates["switches"], [
            {"entity_id": "switch.relay", "name": "switch.relay", "area": "Study",
             "platform": "example", "available": False}
        ])
        self.assertEqual(candidates["scripts"], ["script.matter_shelly_master_on"])
        self.assertNotIn("raw-device", json.dumps(body))

    async def test_non_admin_rejected_before_local_state_read(self):
        self.request["hass_user"].is_admin = False
        self.hass.states = SimpleNamespace(async_all=Mock())
        with self.assertRaises(panel.Unauthorized):
            await PageView().get(self.request)
        self.hass.states.async_all.assert_not_called()

    async def test_missing_state_provider_keeps_manual_mode(self):
        status, body = await PageView().get(self.request)
        self.assertEqual(status, 200)
        self.assertEqual(body["light_candidates"], {"switches": [], "lights": [], "scripts": []})


class CompositeLightPanel(unittest.TestCase):
    run_js = guided.GuidedPanelBehaviour.run_js

    @classmethod
    def setUpClass(cls):
        guided.GuidedPanelBehaviour.setUpClass()
        cls.bundle = guided.GuidedPanelBehaviour.bundle

    def test_white_only_does_not_imply_colour(self):
        result = self.run_js("""
          const statuses = bulb => lightPlanCapabilities(bulb).map(f => f.status);
          process.stdout.write(JSON.stringify([
            statuses({color_modes:["color_temp"]}),
            statuses({color_modes:["rgbww","color_temp"]}),
            statuses({color_modes:["onoff"]}),
            statuses({color_modes:["rgb"],available:false}),
            statuses(null)
          ]));
        """)
        self.assertEqual(result[0], ["Rilevata", "Rilevata", "Non dichiarata"])
        self.assertEqual(result[1], ["Rilevata"] * 3)
        self.assertEqual(result[2], ["Non dichiarata"] * 3)
        self.assertEqual(result[3], ["Da verificare"] * 3)
        self.assertEqual(result[4], result[3])

    def test_exposure_area_availability_and_template_advice(self):
        result = self.run_js("""
          const bulb = {entity_id:"light.bulb", platform:"example", area:"Study", available:false};
          const relay = {entity_id:"switch.power", area:"Room"};
          const data = {reports:{inventory:{available:true,data:{endpoints:[
            {entity_id:"switch.power"},{endpoint:{entity_id:"light.bulb"}}
          ]}}}};
          process.stdout.write(JSON.stringify(lightPlanWarnings(data, relay, bulb, {}, true, [])));
        """)
        warnings = " ".join(result)
        for label in ("diverse", "non è disponibile", "già in uso", "Matter", "duplicati", "switch.power", "light.bulb"):
            self.assertIn(label, warnings)

    def test_missing_scripts_for_inferred_or_explicit_colour(self):
        result = self.run_js("""
          const scripts = ["on","off","set_level","set_temperature"]
            .map(key => "script.matter_shelly_master_" + key);
          const data = {light_candidates:{scripts}, reports:{inventory:{available:true,data:{endpoints:[]}}}};
          const check = (modes, selected) => lightPlanWarnings(data, null, {color_modes:modes}, null, false, selected);
          process.stdout.write(JSON.stringify([
            check(["color_temp"], []), check(["rgb"], []), check(["color_temp"], ["color"]),
            check(["rgb"], ["brightness"])
          ]));
        """)
        self.assertEqual(result[0], [])
        self.assertIn("set_rgb", result[1][0])
        self.assertIn("set_hs", result[1][0])
        self.assertEqual(result[1], result[2])
        self.assertEqual(result[3], [])

    def test_manual_pair_without_reports_is_allowed(self):
        result = self.run_js("""
          const pair = {power_entity:"switch.power",feature_entity:"light.bulb",master_entity:"light.virtual"};
          const warnings = lightPlanWarnings({}, null, {entity_id:pair.feature_entity,manual:true}, null, false, []);
          process.stdout.write(JSON.stringify({warnings, error:lightPlanError(pair)}));
        """)
        self.assertEqual(result["error"], "")
        self.assertIn("Inventario Alexa assente", " ".join(result["warnings"]))
        self.assertIn("light.bulb", " ".join(result["warnings"]))

    def test_incomplete_yaml_never_shows_a_partial_plan(self):
        result = self.run_js("""
          const snippets = {package_yaml:"A",alexa_yaml:"B",semantic_policy_yaml:"C"};
          const output = document.createElement("div");
          process.stdout.write(JSON.stringify(Object.keys(snippets).map(key => {
            renderLightPlan(output,{status:"ready",snippets:{...snippets,[key]:" "}},true);
            return flatten(output).filter(node => node.tagName==="textarea").length;
          })));
        """)
        self.assertEqual(result, [0, 0, 0])
