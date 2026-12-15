"""First-use activity, result interpretation and navigation on a synthetic DOM."""

import unittest

import test_panel_guided_workflow as guided


class ActivityUsabilityTests(unittest.TestCase):
    run_js = guided.GuidedPanelBehaviour.run_js

    @classmethod
    def setUpClass(cls):
        guided.GuidedPanelBehaviour.setUpClass()
        cls.bundle = guided.GuidedPanelBehaviour.bundle

    def test_only_a_completed_comparison_can_report_no_changes(self):
        results = self.run_js("""
          const counts = Object.fromEntries([
            "endpoints_added", "endpoints_removed", "endpoints_renamed", "endpoints_changed",
            "groups_added", "groups_removed", "groups_renamed", "groups_changed",
            "memberships_added", "memberships_removed", "endpoint_room_changes"
          ].map(key => [key, 0]));
          const report = {available:true, generated_at:new Date(now).toISOString(), counts};
          state.data = {reports:{diff_inventory:report}};
          const results = ["skipped","error","unknown","ok"].map(status => {
            report.observation = {status,reason:status === "skipped" ? "not_enough_inventory_reports" : ""};
            return activityEvents()[0];
          });
          delete counts.groups_removed;
          results.push(activityEvents()[0]);
          process.stdout.write(JSON.stringify(results));
        """)
        for event in results[:3]:
            self.assertEqual(event["summary"], "")
            self.assertEqual(event["category"], "review")
        self.assertIn("due inventari", results[0]["detail"])
        self.assertEqual(results[3]["summary"], "Nessuna differenza rilevata.")
        self.assertEqual(results[4]["summary"], "")

    def test_empty_instructions_follow_navigation_and_need_distinct_versions(self):
        result = self.run_js("""
          state.inventoryHistory = [{path:"same"}, {path:"same"}];
          process.stdout.write(JSON.stringify([false,true].map(active => {
            workspace.enabled = active;
            renderActivityStudio();
            const nodes = flatten(document.getElementById("activity-studio"));
            return [nodes.find(el => el.attrs.role === "status").textContent,
              nodes.find(el => el.textContent === "Scegli le versioni").disabled];
          })));
        """)
        self.assertIn("Panoramica", result[0][0])
        self.assertIn("Casa", result[1][0])
        self.assertTrue(all(disabled for _, disabled in result))

    def test_show_saved_differences_even_when_feed_has_another_filter(self):
        result = self.run_js("""
          const report = {available:true, generated_at:new Date(now).toISOString(),
            counts:{groups_added:1}, data:{groups_added:[{name:"Example"}]}, observation:{status:"ok"}};
          state.data = {reports:{diff_inventory:report}};
          state.activityFilter = "changes";
          buildDiffRows();
          const opened = [];
          openResolveItem = item => opened.push(item);
          const draw = () => {
            renderActivityStudio();
            return flatten(document.getElementById("activity-studio")).find(el => el.textContent === "Vedi le differenze");
          };
          for (const active of [false,true]) {
            workspace.enabled = active;
            draw().events.click();
          }
          report.observation.status = "error";
          process.stdout.write(JSON.stringify({opened, failedLink:!!draw()}));
        """)
        self.assertEqual(result["opened"], [dict(view="inventory", reportId="detail-insights",
                                                scope="insight", insightFilter="diff")] * 2)
        self.assertFalse(result["failedLink"])

    def test_recent_observations_from_previous_runtime_keep_their_historical_scope(self):
        events = self.run_js("""
          const recent = {available:true, generated_at:new Date(now).toISOString(), observation:{status:"ok"}};
          state.data = {setup:{inventory_current:false, session_current:false},
            reports:{inventory:recent, check_alexa_session:recent}};
          process.stdout.write(JSON.stringify(activityEvents()));
        """)
        self.assertEqual(len(events), 2)
        for event in events:
            self.assertEqual(event["category"], "review")
            self.assertEqual(event["label"], "Lettura precedente")

    def test_expired_recovery_link_cannot_leave_another_report_selected(self):
        result = self.run_js("""
          const source = {path:"example", file:"example.json", recoverable:1};
          state.data = {reports:{apply_repair_plan:{...source, available:true, history:[source]}}};
          buildHistoryRows();
          renderActivityStudio();
          const select = document.getElementById("rollback-report");
          select.value = "other";
          state.historyRows = [{...state.historyRows[0], path:"other", file:"other.json"}];
          flatten(document.getElementById("activity-studio"))
            .find(el => el.textContent.startsWith("Prepara il ripristino")).events.click();
          process.stdout.write(JSON.stringify([select.value, document.getElementById("rollback-preview").disabled,
            document.getElementById("rollback-status").textContent]));
        """)
        self.assertEqual(result[:2], ["", True])
        self.assertIn("Scegli di nuovo", result[2])

    def test_optional_steps_and_failed_queue_preview_are_identifiable(self):
        result = self.run_js("""
          state.data = {reports:{
            audit_alexa_yaml:{available:false, reason:"OPTIONAL_UNAVAILABLE"},
            run_voice_ready_check:{available:true, generated_at:new Date(now).toISOString(),
              counts:{ok:1, completed:1, steps:2, optional_unavailable:1, errors:0, skipped:0, blocked:0}},
            inventory:{available:true, counts:{endpoints:0,groups:0}}
          }};
          state.lastQueueResult = {execute:false, results:[{action:{id:"a"}, ok:false, outcome:"failed"}]};
          process.stdout.write(JSON.stringify(Object.fromEntries(activityEvents().map(event => [event.key || "queue",event]))));
        """)
        self.assertNotEqual(result["audit_alexa_yaml"]["title"], "Report")
        self.assertIn("facoltativi non disponibili 1", result["run_voice_ready_check"]["summary"])
        self.assertIn("Nessuna modifica applicata", result["queue"]["detail"])
        self.assertIn("fallito", result["queue"]["lines"][0])
        self.assertEqual(result["inventory"]["summary"], "Dispositivi 0 · Gruppi 0")
