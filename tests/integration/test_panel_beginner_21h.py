"""First-use feedback must refer to the current data and the selected action."""

import unittest

import test_panel_guided_workflow as guided


class BeginnerFeedbackTests(unittest.TestCase):
    run_js = guided.GuidedPanelBehaviour.run_js

    @classmethod
    def setUpClass(cls):
        guided.GuidedPanelBehaviour.setUpClass()
        cls.bundle = guided.GuidedPanelBehaviour.bundle

    def test_activity_separates_verified_location_from_uncertain_operation(self):
        data = self.run_js("""
          const move = {ok:false, membership:"destination", label:"Luce", from:"A", to:"B",
            addId:"add", removeId:"remove"};
          const queue = state.lastQueueResult = {execute:true, moves:[move],
            results:[{action:{id:"add"},ok:false, outcome:"unknown"}]};
          const verified = activityEvents()[0];
          queue.results.push({action:{id:"other"},ok:false, outcome:"unknown"});
          const mixed = activityEvents()[0];
          queue.results = [];
          move.membership = "both";
          const pending = activityEvents()[0];
          process.stdout.write(JSON.stringify({verified,mixed,pending,ok:move.ok}));
        """)
        self.assertEqual(data["verified"]["category"], "changes")
        self.assertEqual(data["verified"]["label"], "Stanze ricontrollate")
        self.assertIn("senza ripeterli", data["verified"]["detail"])
        self.assertIn("Esito iniziale incerto", data["verified"]["lines"][0])
        self.assertFalse(data["ok"])
        self.assertEqual(data["mixed"]["category"], "review")
        self.assertEqual(data["pending"]["category"], "review")

    def test_late_rollback_preview_cannot_replace_newer_choice(self):
        data = self.run_js("""
          state.historyRows = ["a","b"].map(path=>({path,file:path+".json",
            reportKey:"apply_repair_plan",recoverable:1}));
          const select = document.getElementById("rollback-report");
          const status = document.getElementById("rollback-status");
          const pending = [];
          runAction = (service,args) => new Promise(resolve=>pending.push({service,args,resolve}));
          select.value="a"; const slow = previewRollback();
          select.value="b"; const fast = previewRollback();
          const report = {available:true,revision:"b",file:"result.json",data:{results:[]}};
          state.data = {reports:{rollback_apply_report:report}};
          const result = {observed:true,report_file:report.file,report_revision:"b",message:"Secondo"};
          pending[1].resolve(result); await fast;
          pending[0].resolve({...result,message:"Primo"}); await slow;
          const newer = status.textContent;
          const changed = previewRollback();
          pending[2].resolve({...result,report_revision:"old"}); await changed;
          process.stdout.write(JSON.stringify({newer,changed:status.textContent,calls:pending}));
        """)
        self.assertEqual(data["newer"], "b.json · Secondo")
        self.assertIn("risultato è cambiato", data["changed"])
        self.assertEqual(data["calls"], [
            {"service": "rollback_apply_report", "args": {"report_path": path}}
            for path in ("a", "b", "b")
        ])

    def test_missing_check_is_not_zero_and_shortcut_only_opens_tool(self):
        data = self.run_js("""
          state.data = {reports:{}}; state.view = "yaml";
          const wrap = document.getElementById("insight-summary");
          const calls = [];
          openWorkspaceTool = key=>calls.push(key);
          runAction = ()=>{throw Error("unexpected service call");};
          renderInsightSummary();
          const empty = wrap.children[0].textContent;
          wrap.children[1].events.click();
          state.data.reports.audit_alexa_yaml = {available:true,counts:{warnings:0}};
          renderInsightSummary();
          process.stdout.write(JSON.stringify({empty,calls,
            tiles:wrap.children.map(el=>el.children.map(node=>node.textContent))}));
        """)
        self.assertIn("Nessun controllo", data["empty"])
        self.assertEqual(data["calls"], ["audit_alexa_yaml"])
        self.assertEqual(data["tiles"], [["Avvisi in alexa.yaml", 0]])

    def test_lights_consider_later_pages_only_from_current_inventory(self):
        data = self.run_js("""
          const report = {available:true,endpoints_complete:true,groups_complete:true,
            generated_at:new Date(now).toISOString(),counts:{endpoints:2},max_panel_rows:1,
            data:{endpoints:[{entity_id:"light.first"}]}};
          state.data = {reports:{inventory:report}};
          const check = () => {
            const reports = lightPlanReports();
            return {ids:[...lightPlanSuggestions(reports)],
              text:lightPlanWarnings({reports},null,{entity_id:"light.second"},null,true,[]).join(" ")};
          };
          const partial = check();
          editorPages.set(report,{data:{endpoints:[...report.data.endpoints,{entity_id:"light.second"}]}});
          const full = check();
          state.data.reports.inventory = {...report};
          process.stdout.write(JSON.stringify({partial,full,replaced:check()}));
        """)
        self.assertIn("Elenco Alexa incompleto", data["partial"]["text"])
        self.assertNotIn("light.second", data["partial"]["ids"])
        self.assertIn("light.second", data["full"]["ids"])
        self.assertIn("light.second", data["full"]["text"])
        self.assertIn("Rischio di comandi duplicati", data["full"]["text"])
        self.assertNotIn("incompleto", data["full"]["text"])
        self.assertEqual(data["replaced"], data["partial"])
