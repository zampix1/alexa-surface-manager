"""First-use decisions and read-only recovery, with a synthetic browser DOM."""

import unittest

import test_panel_guided_workflow as guided


class FirstVisitTests(unittest.TestCase):
    run_js = guided.GuidedPanelBehaviour.run_js

    @classmethod
    def setUpClass(cls):
        guided.GuidedPanelBehaviour.setUpClass()
        cls.bundle = guided.GuidedPanelBehaviour.bundle

    def test_only_explicit_classic_overrides_guided_even_when_storage_is_blocked(self):
        data = self.run_js("""
          const output = [preferredWorkspace()];
          for (const value of [null, "classic", "guided", "unexpected"]) {
            globalThis.localStorage = {getItem:key=>key===workspacePreference ? value : null};
            output.push(preferredWorkspace());
          }
          globalThis.localStorage = {getItem(){throw Error("blocked");}};
          output.push(preferredWorkspace());
          process.stdout.write(JSON.stringify(output));
        """)
        self.assertEqual(data, [True, True, False, True, True, True])

    def test_first_read_and_comparison_do_not_imply_a_complete_analysis(self):
        data = self.run_js("""
          const fresh = {available:true, generated_at:new Date(now).toISOString(),
            observation:{status:"ok",ok:true}};
          const reports = {inventory:{...fresh,groups_complete:true,endpoints_complete:true}};
          state.data = {reports};
          const stage = () => homeReadingStage(state.data, deriveOverviewStatus(state.data));
          const phases = [stage()];
          reports.audit_alexa_to_ha = {...fresh,counts:{area_mismatch:1}};
          phases.push(stage());
          reports.build_voice_ready_report = {...fresh,counts:{critical:1}};
          phases.push(stage());
          delete reports.build_voice_ready_report;
          reports.audit_alexa_to_ha = {available:false,reason:"error"};
          phases.push(stage());
          delete reports.audit_alexa_to_ha;
          reports.inventory.groups_complete = false;
          phases.push(stage());
          reports.inventory.groups_complete = true;
          state.data.setup = {inventory_current:false};
          phases.push(stage());
          process.stdout.write(JSON.stringify(phases));
        """)
        self.assertEqual(data, ["read", "compared", "", "", "", ""])

    def test_completed_action_links_to_result_without_an_empty_draft(self):
        data = self.run_js("""
          const action = {service:"rename_endpoint",target:"Lampada"};
          state.lastQueueResult = {execute:true,results:[{action,ok:true}]};
          const labels = () => {
            renderActivityStudio();
            return flatten(document.getElementById("activity-studio")).map(el=>el.textContent);
          };
          const before = labels();
          state.heldSelections = [action];
          const after = labels();
          process.stdout.write(JSON.stringify([before.includes("Vedi ultimo esito"),
            before.includes("Rivedi la coda"),after.includes("Rivedi la coda"),
            after.includes("In sospeso 1"),after.some(s=>s.includes("In bozza · 0"))]));
        """)
        self.assertEqual(data, [True, False, True, True, False])

    def test_readback_distinguishes_current_location_from_initial_receipt(self):
        data = self.run_js("""
          const change = {operation:"move",endpoint:{name:"Lampada"},source:{name:"Studio"},
            destination:{name:"Cucina"}};
          const action = {id:"add",deviceChange:change};
          const row = {action,ok:false,error:"action_unverified"};
          const move = {addId:action.id,from:"Studio",to:"Cucina",ok:false};
          state.lastQueueResult = {execute:true,results:[row],moves:[move]};
          const show = () => {
            renderDeviceReview([]);
            return flatten(deviceField("review")).map(el=>el.textContent).join(" ");
          };
          move.membership = "both";
          const partial = show();
          move.membership = "destination";
          const readback = show();
          const confirmed = row.ok;
          row.ok = move.ok = true;
          process.stdout.write(JSON.stringify([partial,readback,confirmed,show()]));
        """)
        self.assertIn("Controlla le stanze", data[0])
        self.assertIn("Non ripeterlo", data[1])
        self.assertNotIn("Verificato su Alexa", data[1])
        self.assertFalse(data[2])
        self.assertIn("da «Cucina» a «Studio»", data[3])
