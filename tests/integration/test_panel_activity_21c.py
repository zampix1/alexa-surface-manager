"""Activity view uses saved reports and the browser queue, never a cloud call."""

import unittest

import test_panel_guided_workflow as guided


class ActivityTests(unittest.TestCase):
    run_js = guided.GuidedPanelBehaviour.run_js

    @classmethod
    def setUpClass(cls):
        guided.GuidedPanelBehaviour.setUpClass()
        cls.bundle = guided.GuidedPanelBehaviour.bundle

    def test_empty_state_and_tool_links(self):
        result = self.run_js("""
          const opened = [];
          openWorkspaceTool = (...args) => opened.push(args);
          renderActivityStudio();
          const nodes = flatten(document.getElementById("activity-studio"));
          const buttons = nodes.filter(el => el.tagName === "button");
          const disabled = buttons.filter(el => el.disabled).map(el => el.textContent);
          for (const btn of buttons) if (!btn.disabled && !btn.hidden) btn.events.click();
          process.stdout.write(JSON.stringify({opened, disabled, empty:nodes.some(el => el.textContent.includes("Ancora nessuna attività"))}));
        """)
        self.assertTrue(result["empty"])
        self.assertEqual(result["disabled"], ["Scegli le versioni", "Scegli il report"])
        self.assertCountEqual(result["opened"], [
            ["export_report", "csv"], ["export_report", "markdown"], ["prune_reports", ""],
            ["build_repair_plan", ""], ["apply_repair_plan", ""],
            ["build_autofix_plan", ""], ["apply_autofix_plan", ""],
        ])

    def test_latest_payload_only_and_filtered_outcomes(self):
        result = self.run_js("""
          const stamp = new Date(now - 1000).toISOString();
          state.data = {reports:{
            inventory:{available:true, generated_at:stamp, counts:{endpoints:2}, history:[
              {path:"one",generated_at:stamp}, {path:"two",generated_at:stamp}]},
            apply_repair_plan:{available:true, generated_at:stamp, observation:{execute:false,status:"DRY_RUN"},
              data:{results:[{status:"DRY_RUN"}]}},
            apply_ha_area_suggestions:{available:true, generated_at:stamp, observation:{execute:true},
              data:{results:[{ok:true,status:"APPLIED"}]}},
            build_repair_plan:{available:false, reason:"ERROR", history:[{counts:{applied:5}}]},
            build_autofix_plan:{available:false, reason:"MISSING"}
          }};
          buildHistoryRows();
          renderActivityStudio();
          const nodes = () => flatten(document.getElementById("activity-studio"));
          const kinds = () => nodes().filter(el => el.tagName === "li").map(el => el.dataset.category);
          const before = kinds();
          const filter = nodes().find(el => el.tagName === "select");
          filter.value = "review";
          filter.events.change();
          renderActivityStudio();
          process.stdout.write(JSON.stringify({before, after:kinds(),
            compare:nodes().find(el => el.textContent === "Scegli le versioni").disabled}));
        """)
        self.assertCountEqual(result["before"], ["reports", "preview", "changes", "review"])
        self.assertEqual(result["after"], ["review"])
        self.assertFalse(result["compare"])

    def test_comparison_uses_known_counters_and_flags_old_evidence(self):
        result = self.run_js("""
          state.data = {reports:{diff_inventory:{available:true,
            generated_at:new Date(now - 48*3600000).toISOString(), observation:{status:"ok"},
            counts:{endpoints_added:3, groups_renamed:1, memberships_removed:2, unexpected:"internal"}}}};
          const event = activityEvents()[0];
          process.stdout.write(JSON.stringify([event.category,event.summary,activityCounts("diff_inventory", {})]));
        """)
        self.assertEqual(result, ["review", "Dispositivi aggiunti 3 · Gruppi rinominati 1 · Assegnazioni rimosse 2", ""])

    def test_partial_move_is_one_uncertain_event_with_held_draft(self):
        result = self.run_js("""
          state.heldSelections = ["other"];
          state.selectedActions.set("draft", {target:"Office"});
          state.lastQueueResult = {execute:true, generated_at:new Date(now).toISOString(),
            results:[{action:{id:"a"},ok:true},{action:{id:"b"},ok:false}],
            moves:[{addId:"a",removeId:"b",from:"Office",to:"Room",membership:"both",label:"Lamp",ok:false}]};
          renderActivityStudio();
          const nodes = flatten(document.getElementById("activity-studio"));
          process.stdout.write(JSON.stringify({text:nodes.map(el=>el.textContent).join(" "),
            kind:nodes.find(el=>el.tagName==="li").dataset.category}));
        """)
        self.assertEqual(result["kind"], "review")
        self.assertIn("0 su 1 con riscontro", result["text"])
        self.assertIn("entrambe le stanze", result["text"])
        self.assertIn("In bozza · 1 · In sospeso 1", result["text"])

    def test_recovery_only_preselects_compatible_report(self):
        result = self.run_js("""
          const report = {path:"demo",file:"demo.json",recoverable:1};
          state.data = {reports:{
            apply_repair_plan:{...report, available:true, history:[report]},
            prune_reports:{...report, available:true, history:[report]}
          }};
          buildHistoryRows();
          renderActivityStudio();
          const choices = flatten(document.getElementById("activity-studio")).filter(el=>el.textContent.startsWith("Prepara il ripristino"));
          const select = document.getElementById("rollback-report");
          choices[0].events.click();
          const selected = select.value;
          select.value = "";
          state.historyRows = [];
          choices[0].events.click();
          process.stdout.write(JSON.stringify([choices.length,selected,select.value]));
        """)
        self.assertEqual(result, [1, "demo", ""])
