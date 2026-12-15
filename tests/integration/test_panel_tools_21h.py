"""Verify the novice-facing catalogue without sending any service request."""

import unittest

import test_panel_guided_workflow as guided


class ToolGuidanceTests(unittest.TestCase):
    run_js = guided.GuidedPanelBehaviour.run_js

    @classmethod
    def setUpClass(cls):
        guided.GuidedPanelBehaviour.setUpClass()
        cls.bundle = guided.GuidedPanelBehaviour.bundle

    def test_both_layouts_explain_requirements_and_preserve_technical_identity(self):
        result = self.run_js("""
          const missed = [];
          for (workspace.enabled of [true, false]) {
            for (const entry of toolCatalog) {
              const nodes = flatten(toolCardEl(entry));
              const hint = nodes.find(n=>n.className?.startsWith("tool-requirement")
                || n.className?.startsWith("tool-availability"));
              if (!hint?.textContent || !nodes.some(n=>n.tagName==="code" && n.textContent===entry.service)
                  || (entry.simulation && /^(Applica|Esegue|Allinea|Elimina) /.test(entry.description))
                  || (entry.availability && nodes.some(n=>n.tagName==="button"))) missed.push(toolKey(entry));
            }
          }
          process.stdout.write(JSON.stringify(missed));
        """)
        self.assertEqual(result, [])

    def test_unaccented_search_and_common_words_find_corresponding_cards(self):
        result = self.run_js("""
          const search = term=>{
            state.toolSearch = term;
            return visibleToolEntries().map(toolKey);
          };
          process.stdout.write(JSON.stringify([
            search("rele lampadina"),search("doppioni"),search("spegni le luci"),
            search("Esporta l’ultimo report in CSV"),search("Simula la scrittura di alexa.yaml")
          ]));
        """)
        self.assertIn("build_master_feature_create_plan/", result[0])
        self.assertIn("build_rename_advisor/", result[1])
        self.assertIn("build_voice_command_report/", result[2])
        self.assertEqual(result[3], ["export_report/csv"])
        self.assertEqual(result[4], ["apply_alexa_yaml_plan/"])
