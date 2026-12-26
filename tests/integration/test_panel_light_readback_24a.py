"""Read-only light card, local references and wizard defaults using synthetic data."""

import unittest

import test_panel_guided_workflow as guided


class LightCard(unittest.TestCase):
    run_js = guided.GuidedPanelBehaviour.run_js

    @classmethod
    def setUpClass(cls):
        guided.GuidedPanelBehaviour.setUpClass()
        cls.bundle = guided.GuidedPanelBehaviour.bundle

    def test_refresh_handles_policy_error_removal_and_recovery(self):
        result = self.run_js("""
          const card = new Element("div"), list = document.getElementById("composite-list");
          list.parentElement = new Element("details");
          const row = {master_entity:"light.master", status:"power_off", bulb_state:"on", reported_at:1};
          const initial = {checked_at:2, available:true, rows:[row]};
          state.data = {light_status:initial};
          const urls = [];
          authFetch = async url => {urls.push(url); return {ok:true}};
          const text = el => flatten(el).map(x=>x.textContent).join(" ");
          const refresh = async snap => {
            readJson = async () => snap;
            const button = flatten(card).find(el=>el.id==="refresh-light");
            button.isConnected = true;
            await button.events.click();
            return [card.hidden,text(card)];
          };
          renderLightStatus(card, row.master_entity);
          const powerOff = text(card);
          const invalid = await refresh({available:false,rows:[],checked_at:3});
          const missing = await refresh({available:true,rows:[],checked_at:4});
          const recovered = await refresh({available:true,checked_at:5,rows:[
            {...row,status:"reported",reported_at:5}]});
          const failed = await refresh({rows:[]});
          process.stdout.write(JSON.stringify({powerOff,invalid,missing,recovered,failed,urls,list:text(list)}));
        """)
        self.assertIn("Spenta", result["powerOff"])
        self.assertIn("Ultimo stato noto della lampadina · accesa", result["powerOff"])
        self.assertEqual(result["urls"], ["/api/alexa_surface_manager/panel-data?light_status=1"] * 4)
        for key in ("invalid", "missing", "recovered", "failed"):
            self.assertFalse(result[key][0])
        self.assertIn("Stato non disponibile", result["invalid"][1])
        self.assertIn("non risulta più abbinata", result["missing"][1])
        self.assertIn("Ultimo riscontro HA", result["recovered"][1])
        self.assertIn("Accesa", result["list"])
        self.assertIn("Aggiornamento non riuscito", result["failed"][1])
        self.assertIn("Accesa", result["failed"][1])

    def test_unlinked_reference_does_not_count_as_local_or_exposed(self):
        result = self.run_js("""
          globalThis.Option = function(label, value) {this.value = value;};
          const ha = {entity_id:"light.bulb",manufacturer:"Home Assistant",ha:{status:"found"}};
          const external = {...ha,manufacturer:"Example",ha:{status:"unlinked"}};
          Object.assign(workspace, {enabled:true,devices:true,source:"ha"});
          const local = workspaceFilter([{device:external},{device:ha}]);
          const exposure = device => lightPlanWarnings({reports:{
            inventory:{available:true,data:{endpoints:[device]}}}},null,ha,null,true,[]);
          process.stdout.write(JSON.stringify([local.map(r=>r.device.manufacturer),
            exposure(external), exposure(ha)]));
        """)
        self.assertEqual(result[0], ["Home Assistant"])
        self.assertFalse(result[1])
        self.assertIn("duplicati", result[2][0])

    def test_external_device_does_not_inherit_a_local_finding(self):
        result = self.run_js("""
          const ext = {entity_id:"light.bulb",manufacturer:"Example",ha:{status:"unlinked"},
            endpoint_id_masked:"external"};
          const inventory = {assignments:new Map()};
          const findings = new Map([["entity:light.bulb",{diagnosticSources:["local"],causes:["local"]}]]);
          homeConnection = () => ({historical:false});
          overviewReport = () => ({});
          reportTimestamp = () => "2026-01-01T10:00:00Z";
          reportFreshness = () => ({kind:"fresh"});
          reportHasFailure = () => false;
          process.stdout.write(JSON.stringify(homeDetails(ext,inventory,findings).warnings));
        """)
        self.assertEqual(result, [])

    def test_wizard_prefills_physical_components_only(self):
        result = self.run_js("""
          const get = document.getElementById;
          const form = get("form");
          form.elements = {namedItem:get};
          form.querySelectorAll = () => [];
          document.body = new Element("body");
          Element.prototype.showModal = function(){this.open=true};
          Element.prototype.querySelector = get;
          Element.prototype.cloneNode = function(){return new Element(this.tagName)};
          Element.prototype.focus = () => {};
          const bulb = {entity_id:"light.bulb",manufacturer:"Home Assistant",endpoint_id_masked:"a"};
          const master = {...bulb,entity_id:"light.master",endpoint_id_masked:"b"};
          const external = {...bulb,manufacturer:"Example",ha:{status:"unlinked"},endpoint_id_masked:"c"};
          deviceInventory = () => ({devices:[bulb,master,external]});
          state.data = {reports:{},light_candidates:{lights:[bulb, master]},
            light_status:{available:true,rows:[{master_entity:master.entity_id}]}};
          const check = id => {
            for (const key of ["power_entity","feature_entity","master_entity","name","area"]) get(key).value="";
            state.homeDevice = {id};
            openLightPlan();
            return get("feature_entity").value;
          };
          process.stdout.write(JSON.stringify([check("a"),check("b"),check("c"),
            lightPlanWarnings(state.data,null,master,null,true,[])]));
        """)
        self.assertEqual(result[:3], ["light.bulb", "", ""])
        self.assertIn("è già una luce composta", result[3][0])
