"""First-use checks for the composite light dialog with an offline DOM."""

import unittest

import test_panel_guided_workflow as guided


class LightDialog(unittest.TestCase):
    run_js = guided.GuidedPanelBehaviour.run_js

    @classmethod
    def setUpClass(cls):
        guided.GuidedPanelBehaviour.setUpClass()
        cls.bundle = guided.GuidedPanelBehaviour.bundle

    def test_preview_matches_manual_and_automatic_choices(self):
        result = self.run_js("""
          const data = {master_entity:"light.master", power_entity:"switch.power",
            feature_entity:"light.bulb", name:"Lampada", area:"Sala", verified_matter:false,
            supported_features:["brightness"]};
          const row = {...data, inferred_supported_features:["brightness","color"]};
          const auto = {...data, supported_features:[]};
          const mismatches = [{name:"Altra"}, {area:"Studio"}, {verified_matter:true}, {ha_state:true},
            {power_entity:"switch.other"}, {feature_entity:"light.other"}, {master_entity:"light.other"},
            {supported_features:["color"]}, {supported_features:row.inferred_supported_features},
            {supported_features:null}];
          process.stdout.write(JSON.stringify({
            manual:lightPlanMatches(row,data),
            auto:lightPlanMatches({...row,supported_features:row.inferred_supported_features},auto),
            wrongAuto:lightPlanMatches(row,auto),
            wrongManual:mismatches.some(change=>lightPlanMatches({...row,...change},data))
          }));
        """)
        self.assertEqual(result, {"manual": True, "auto": True, "wrongAuto": False, "wrongManual": False})

    def test_dialog_keeps_choices_by_bulb_and_discards_only_stale_previews(self):
        result = self.run_js("""
          const get = document.getElementById;
          const form = get("form"), output = get(".light-result");
          const check = Object.assign(new Element("input"),{value:"brightness"});
          form.elements = {namedItem:get};
          form.querySelectorAll = () => [check];
          for (const key of ["power_entity","feature_entity","master_entity","name","area"]) get(key).value="";
          document.body = new Element("body");
          Element.prototype.showModal = function(){this.open=true};
          Element.prototype.querySelector = get;
          Element.prototype.cloneNode = function(){return new Element(this.tagName)};
          Element.prototype.focus = () => {};
          state.data = {reports:{},light_candidates:{lights:[
            {entity_id:"light.bulb",platform:"matter"}, {entity_id:"light.other",platform:"example"}
          ]}};
          openLightPlan();
          const input = (key,value) => {
            get(key).value=value;
            form.events.input({target:get(key)});
          };
          input("power_entity","switch.relay");
          input("feature_entity","light.bulb");
          input("master_entity","light.bulb");
          await form.events.submit({preventDefault(){}});
          const invalid = output.textContent;
          input("master_entity","light.master");
          const corrected = output.textContent;
          const initial = get("template").value;
          input("template","scripts");
          check.checked=true;
          form.events.input({target:check});
          input("feature_entity","light.other");
          const other = check.checked;
          input("template","ha_state");
          const requirements = get("#light-requirements").textContent;
          let generic;
          runAction = async (_, data) => {generic=data; return {observed:false, message:"preview"};};
          await form.events.submit({preventDefault(){}});
          input("feature_entity","light.bulb");
          const restored = [get("template").value,check.checked];
          let finish;
          runAction = () => new Promise(resolve=>{finish=resolve});
          const pending = form.events.submit({preventDefault(){}});
          input("master_entity","light.master ");
          const unchanged = output.textContent;
          input("name","Lampada");
          finish({observed:false,message:"late"});
          await pending;
          process.stdout.write(JSON.stringify({invalid,corrected,initial,other,restored,unchanged,generic,requirements,edited:output.textContent}));
        """)
        self.assertIn("tre ID diversi", result["invalid"])
        self.assertEqual(result["corrected"], "")
        self.assertEqual(result["initial"], "matter")
        self.assertFalse(result["other"])
        self.assertTrue(result["generic"]["ha_state"])
        self.assertFalse(result["generic"]["verified_matter"])
        self.assertIn("Temperatura del bianco", result["requirements"])
        self.assertEqual(result["restored"], ["scripts", True])
        self.assertIn("in corso", result["unchanged"])
        self.assertIn("Genera di nuovo", result["edited"])
