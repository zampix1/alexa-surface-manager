"""Exercise the five destinations and their shared, non-dispatching command index."""

import unittest

import test_panel_guided_workflow as guided


class WorkspaceTests(unittest.TestCase):
    run_js = guided.GuidedPanelBehaviour.run_js

    @classmethod
    def setUpClass(cls):
        guided.GuidedPanelBehaviour.setUpClass()
        cls.bundle = guided.GuidedPanelBehaviour.bundle

    def test_all_entries_searchable_by_previous_current_and_guided_name(self):
        result = self.run_js("""
          const missed = [];
          for (const entry of toolCatalog) {
            for (const label of [entry.previousTitle, entry.task, entry.service, entry.title]) {
              state.toolSearch = label;
              if (!label || !visibleToolEntries().includes(entry)) missed.push(entry.service);
            }
          }
          process.stdout.write(JSON.stringify(missed));
        """)
        self.assertEqual(result, [])

    def test_index_preserves_all_variants_and_never_dispatches(self):
        result = self.run_js("""
          workspace.enabled = true;
          renderWorkspaceIndex(toolCatalog);
          const root = document.getElementById("workspace-index");
          const buttons = flatten(root).filter(e => e.tagName === "button");
          const selected = [], calls = [];
          openWorkspaceTool = (service, variant="") => selected.push(service + "/" + variant);
          runAction = (...args) => calls.push(args);
          for (const button of buttons) button.events.click();
          process.stdout.write(JSON.stringify({selected, calls, expected:toolCatalog.map(toolKey),
            sizes:root.children.map(group => group.children.length - 1)}));
        """)
        self.assertEqual(result["sizes"], [7, 8, 12, 9, 25])
        self.assertEqual(len(set(result["selected"])), 61)
        self.assertCountEqual(result["expected"], result["selected"])
        self.assertIn("export_report/markdown", result["selected"])
        self.assertIn("build_room_sync_plan/external", result["selected"])
        self.assertEqual(result["calls"], [])

    def test_shortcut_resets_filters_and_focuses_exact_variant_without_execution(self):
        result = self.run_js("""
          const cards = toolCatalog.map(entry => ({dataset:{tool:toolKey(entry)},
            focus(){ focused = this.dataset.tool; }, scrollIntoView(){} }));
          const views = [], calls = [];
          let focused = "";
          document.querySelectorAll = () => cards;
          runAction = (...args) => calls.push(args);
          openWorkspaceView = view => views.push(view);
          state.toolCategory = "modifiche";
          state.toolRisk = "mut";
          openWorkspaceTool("export_report","markdown");
          const matches = visibleToolEntries().map(toolKey);
          process.stdout.write(JSON.stringify([views, focused, calls, matches, state.toolRisk, state.toolCategory]));
        """)
        self.assertEqual(result, [["tools"], "export_report/markdown", [], ["export_report/markdown"], "all", "all"])

    def test_filters_intersect_and_never_hide_rows_in_classic_mode(self):
        result = self.run_js("""
          globalThis.Option = function(label, value) {this.value = value;};
          const rows = [
            {device:{duplicate:true,display_categories:["LIGHT"]},type:"Luce"},
            {device:{duplicate:false,display_categories:["LIGHT"]},type:"Luce"},
            {device:{duplicate:true,display_categories:["LIGHT"],entity_id:"light.reading"},type:"Luce"},
            {device:{duplicate:true,display_categories:["THERMOSTAT"]},type:"Termostato"}
          ];
          Object.assign(workspace, {enabled:true,devices:true,type:"Luce",source:"other",duplicates:true});
          const subset = workspaceFilter(rows);
          workspace.enabled = false;
          const classic = workspaceFilter(rows);
          resetWorkspaceFilters();
          workspace.enabled = true;
          process.stdout.write(JSON.stringify([subset.length,subset[0] === rows[0],classic.length,workspaceFilter(rows).length]));
        """)
        self.assertEqual(result, [1, True, 4, 4])

    def test_entity_filters_require_evidence_from_this_home_assistant(self):
        result = self.run_js("""
          globalThis.Option = function(label, value) {this.value = value;};
          const ref = {entity_id:"light.reading",manufacturer:"Home Assistant"};
          const devices = [
            ...["found","unavailable","missing","unknown","unlinked","unexpected"]
              .map(status => ({...ref,ha:{status}})),
            ref, {}, {...ref,manufacturer:"Example",ha:{status:"found"}}
          ];
          const rows = devices.map((device,i) => ({device,i}));
          Object.assign(workspace, {enabled:true,devices:true});
          const groups = {};
          for (const key of ["ha","unavailable","missing","unknown","other",""]) {
            workspace.source = key;
            groups[key] = workspaceFilter(rows).map(row => row.i);
          }
          process.stdout.write(JSON.stringify(groups));
        """)
        self.assertEqual(result, {
            "ha": [0], "unavailable": [1], "missing": [2], "unknown": [3, 5, 6],
            "other": [4, 7, 8], "": list(range(9)),
        })

    def test_navigation_keeps_classic_secondary_views(self):
        result = self.run_js("""
          const pages = {};
          for (const [view] of viewTabs) { state.view = view; pages[view] = workspacePage(); }
          workspace.devices = true;
          state.view = "dashboard";
          process.stdout.write(JSON.stringify([pages,workspacePage()]));
        """)
        self.assertEqual(result, [{
            "dashboard": "home", "actions": "history", "rooms": "rooms", "yaml": "tools",
            "native": "tools", "tools": "tools", "inventory": "devices", "history": "history", "all": "tools",
        }, "devices"])
