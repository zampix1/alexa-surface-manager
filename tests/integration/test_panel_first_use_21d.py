"""Repeatable first-use checks shared by the two navigation layouts."""

import unittest

import test_panel_guided_workflow as guided


class FirstUseTests(unittest.TestCase):
    run_js = guided.GuidedPanelBehaviour.run_js

    @classmethod
    def setUpClass(cls):
        guided.GuidedPanelBehaviour.setUpClass()
        cls.bundle = guided.GuidedPanelBehaviour.bundle

    def test_comparison_requires_two_distinct_versions_even_in_classic_controls(self):
        results = self.run_js("""
          const states = [];
          for (const enabled of [false, true]) {
            workspace.enabled = enabled;
            for (const paths of [[], ["a"], ["a","a"], ["a","b"]]) {
              state.inventoryHistory = paths.map(path => ({path}));
              renderHistoryDiffControls();
              states.push(["selected","before","after"].map(id =>
                document.getElementById("history-diff-" + id).disabled).concat(
                  document.getElementById("history-diff-status").textContent));
            }
          }
          process.stdout.write(JSON.stringify(states));
        """)
        for index, row in enumerate(results):
            self.assertEqual(row[:3], [index % 4 != 3] * 3)
            if index % 4 != 3:
                self.assertIn("Panoramica" if index < 4 else "Casa", row[3])

    def test_comparison_retains_selected_pair_after_refresh(self):
        result = self.run_js("""
          const before = document.getElementById("history-diff-before");
          const after = document.getElementById("history-diff-after");
          const render = paths => {
            state.inventoryHistory = paths.map(path => ({path}));
            renderHistoryDiffControls();
            return [before.value,after.value];
          };
          const first = render(["c","b","a"]);
          before.value = "a";
          after.value = "b";
          process.stdout.write(JSON.stringify([first,render(["d","c","b","a"]),render(["d","c","b"])]));
        """)
        self.assertEqual(result, [["b", "c"], ["a", "b"], ["c", "d"]])

    def test_device_editor_is_part_of_devices_and_forgets_origin_on_close(self):
        result = self.run_js("""
          workspace.enabled = false;
          state.view = "actions";
          state.editorOrigin = {revision:"sample"};
          requestEditorInventory = renderDeviceEditor = () => {};
          deviceField("search").focus = () => {};
          const back = document.getElementById("editor-back");
          const show = open => {
            showDeviceEditor(open);
            return [workspacePage(), back.hidden, !!state.editorOrigin];
          };
          process.stdout.write(JSON.stringify([show(true),show(false),show(true)]));
        """)
        self.assertEqual(result, [
            ["devices", False, True], ["history", True, False], ["devices", True, False]
        ])

    def test_cancel_keeps_preview_and_clears_confirmation_at_the_queue(self):
        result = self.run_js("""
          const status = document.getElementById("queue-status");
          const confirm = document.getElementById("queue-confirm");
          const controls = document.getElementById("execute-controls");
          status.classList = {};
          status.getClientRects = () => [1];
          status.focus = () => { document.activeElement = status; };
          controls.open = true;
          confirm.value = "EXECUTE";
          refreshQueueSelectionControls = renderDeviceEditor = () => {};
          renderActionQueue = () => { status.textContent = "Anteprima disponibile."; };
          runReviewedQueue = async () => "cancelled";
          await runQueuedActions(true);
          process.stdout.write(JSON.stringify([status.textContent, document.activeElement === status,
             confirm.value, controls.open, queueBusy]));
        """)
        self.assertIn("Nessuna modifica inviata", result[0])
        self.assertIn("Anteprima disponibile", result[0])
        self.assertEqual(result[1:], [True, "", True, False])
