"""Room navigation and simulated voice routing without a live Alexa session."""

import json
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from test_c3_confirm_gating import FakeHass, fa
from test_panel_bound_preview import panel
import test_panel_guided_workflow as guided


class RoomApiTests(unittest.TestCase):
    def test_graph_edges_are_bounded_and_masked_on_every_page(self):
        mask = panel.stable_mask("example")
        group = {"child_group_count": 1, "child_group_ids": ["raw-id"],
                 "child_group_ids_masked": [mask, "raw-id", None]}
        payload = {"groups": [group] * (panel.MAX_PANEL_ROWS + 1)}
        for offset in (0, panel.MAX_PANEL_ROWS):
            page = panel._inventory_slice(payload, offset)
            self.assertNotIn("raw-id", json.dumps(page))
            self.assertEqual(page["groups"][0]["child_group_ids_masked"], [mask])
            self.assertTrue(page["groups"][0]["children_incomplete"])

    def test_catalog_uses_voice_report_rules_and_masks_ha_members(self):
        hass = FakeHass(".")
        hass.states = {"light.combined": SimpleNamespace(
            state="off", attributes={"entity_id": ["light.hidden", "light.test"]})}
        data = {"endpoints": [
            {"manufacturer": "Home Assistant", "entity_id": "light.combined",
             "capabilities": ["Alexa.PowerController", "Alexa.ColorTemperatureController"]},
            {"manufacturer": "Home Assistant", "entity_id": "light.test",
             "capabilities": ["Alexa.PowerController", "Alexa.ColorController"]},
            {"display_categories": ["INTERIOR_BLIND"], "capabilities": ["Alexa.RangeController"]},
            {"display_categories": ["LIGHT"], "entity_id": "sensor.test",
             "capabilities": ["Alexa.PowerController"]},
        ]}
        panel._add_ha_context(hass, data)
        combined, lamp, blind, sensor = data["endpoints"]
        self.assertIn(lamp["ha_id_masked"], combined["ha_children_masked"])
        self.assertNotIn("light.hidden", json.dumps(data))
        for endpoint in data["endpoints"]:
            self.assertEqual(endpoint["voice_commands"], [
                cmd for cmd in fa.DEFAULT_VOICE_COMMANDS if fa._voice_command_matches(endpoint, cmd)
            ])
        self.assertEqual(blind["voice_commands"], ["covers"])
        self.assertEqual(sensor["voice_commands"], [])

    def test_floor_name_is_optional_and_respects_entity_area_override(self):
        hass = FakeHass(".")
        hass._entity_registry = SimpleNamespace(entities={"light.test": {"area_id": "area", "device_id": "dev"}})
        hass._device_registry = SimpleNamespace(devices={"dev": {"area_id": "other"}})
        hass._area_registry = SimpleNamespace(areas={
            "area": {"name": "Study", "floor_id": "floor-private"},
            "other": {"name": "Kitchen", "floor_id": "different"},
        })
        floors = SimpleNamespace(floors={"floor-private": {"name": "Upper level"}})
        for registry, expected in ((floors, "Upper level"), (None, None)):
            data = {"endpoints": [{"entity_id": "light.test", "manufacturer": "Home Assistant"}]}
            with patch.object(sys.modules["homeassistant.helpers"], "floor_registry",
                              SimpleNamespace(async_get=lambda hass: registry), create=True):
                panel._add_ha_context(hass, data)
            self.assertEqual(data["endpoints"][0].get("ha_floor"), expected)
            self.assertNotIn("floor-private", json.dumps(data))


class RoomPanelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        guided.GuidedPanelBehaviour.setUpClass()
        cls.bundle = guided.GuidedPanelBehaviour.bundle

    run_js = guided.GuidedPanelBehaviour.run_js
    setup = """
        const mask = id => "sha1:"+Buffer.from(id).toString("hex").slice(0,12).padStart(12,"0");
        const group = (id,name,children,n) => ({group_id_masked:mask(id),name,member_count:n,
          child_group_count:children.length, child_group_ids_masked:children.map(mask)});
        const member = (g,id) => ({group_id_masked:mask(g),member_id_masked:mask(id)});
        const lamp = (id,name) => ({endpoint_id_masked:mask(id),name,display_categories:["LIGHT"],
          voice_commands:["lights_power","room_power"],ha:{area:"Study",domain:"light"}});
        const data = {
          groups:[group("a","Floor",["b"],3),group("b","Study",[],2)],
          members:[member("a","l"),member("a","g"),member("b","l"),member("b","s"),
            {...member("a","echo"),voice_enabled:true,member_name:"Speaker"}],
          endpoints:[{...lamp("l","Reading"),ha_id_masked:"h"},
            {...lamp("g","All lamps"),ha_children_masked:["h"]},
            {name:"Shade",endpoint_id_masked:mask("s"),voice_commands:["covers"],display_categories:["INTERIOR_BLIND"]},
            lamp("x","Missing lamp")]
        };
        const report = {available:true, generated_at:new Date(now).toISOString(),data,revision:"fixture",
          groups_complete:true,endpoints_complete:true,counts:{endpoints:4,groups:2,members:5}};
        state.data = {reports:{inventory:report},setup:{}};
        const host = document.getElementById("room-studio");
        const text = () => flatten(host).map(el=>el.textContent).join(" ");
        const id = key => flatten(host).find(el=>el.id===key);
        authFetch = () => { throw Error("Unexpected network request"); };
    """

    def test_simulation_resets_after_selection_and_rejects_stale_data(self):
        result = self.run_js(self.setup + """
            renderRoomStudio();
            id("studio-simulate").events.click();
            const lights = text();
            id("studio-command").value = "covers";
            id("studio-command").events.change();
            const before = text();
            id("studio-simulate").events.click();
            const covers = text();
            report.generated_at = "2021-01-01T00:00:00Z";
            id("studio-simulate").events.click();
            console.log(JSON.stringify({lights,before,covers,stale:!!id("studio-simulate")}));
        """)
        self.assertIn("Speaker", result["lights"])
        self.assertIn("Missing lamp", result["lights"])
        self.assertIn("Possibili destinatari · 2", result["lights"])
        self.assertIn("tramite il gruppo HA All lamps", result["lights"])
        self.assertIn("Diretto / Study", result["lights"])
        self.assertNotIn("Possibili destinatari", result["before"])
        self.assertRegex(result["covers"], r"Possibili destinatari · 1\s+Shade")
        self.assertFalse(result["stale"])

    def test_cycles_and_incomplete_data_do_not_invent_targets(self):
        result = self.run_js(self.setup + """
            data.groups[1] = group("b","Study",["a","missing"],2);
            delete data.endpoints[0].voice_commands;
            renderRoomStudio();
            id("studio-simulate").events.click();
            const partial = text();
            state.data.setup.inventory_current = false;
            renderRoomStudio();
            const oldAccount = !!id("studio-simulate");
            state.data.setup.inventory_current = true;
            report.groups_complete = false;
            renderRoomStudio();
            console.log(JSON.stringify({partial,oldAccount,incomplete:!!id("studio-simulate")}));
        """)
        self.assertIn("Stima parziale", result["partial"])
        self.assertIn("Dati insufficienti · 1", result["partial"])
        self.assertIn("Più collegamenti", result["partial"])
        self.assertIn("Manca un gruppo", result["partial"])
        self.assertFalse(result["oldAccount"])
        self.assertFalse(result["incomplete"])
