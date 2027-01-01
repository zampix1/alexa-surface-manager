"""Dashboard interactions across refreshes using only synthetic browser state."""

import re
import runpy
import unittest

import test_panel_guided_workflow as guided
from asm_test_paths import COMPONENT


class PaletteTests(unittest.TestCase):
    def test_text_and_control_contrast_in_both_themes(self):
        def luminance(rgb):
            channels = [v / 255 for v in bytes.fromhex(rgb)]
            linear = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in channels]
            return sum(c * weight for c, weight in zip(linear, (.2126, .7152, .0722)))

        styles = runpy.run_path(str(COMPONENT / "panel_css.py"))["PANEL_CSS"]
        for theme in ("light", "dark"):
            block = styles.split(f"color-scheme: {theme};", 1)[1].split("}", 1)[0]
            palette = dict(re.findall(r"--([\w-]+):\s*#([\da-fA-F]{6});", block))

            def contrast(text, background, minimum=4.5):
                with self.subTest(theme=theme, text=text, background=background):
                    low, high = sorted(luminance(palette[key]) for key in (text, background))
                    self.assertGreaterEqual((high + .05) / (low + .05), minimum)

            for background in ("bg", "panel", "panel-2"):
                for text in ("text", "muted", "accent", "warn", "ok", "bad"):
                    contrast(text, background)
            contrast("on-accent", "accent")
            contrast("on-bad", "bad")
            contrast("accent", "accent-soft")
            contrast("field", "panel", 3)


class DashboardTests(unittest.TestCase):
    run_js = guided.GuidedPanelBehaviour.run_js

    @classmethod
    def setUpClass(cls):
        guided.GuidedPanelBehaviour.setUpClass()
        cls.bundle = guided.GuidedPanelBehaviour.bundle

    def test_analysis_serializes_home_reads_and_survives_redraw_and_failure(self):
        result = self.run_js("""
          state.data = fixture.fresh;
          const buttons = id => flatten(document.getElementById(id)).filter(el => el.tagName === "button");
          const analyze = () => buttons("overview-hero")[0];
          const read = () => buttons("guided-start").find(el => el.id === "start-read");
          const calls = [];
          let finish;
          authFetch = async (path, opts) => {
            calls.push([path,JSON.parse(opts.body)]);
            return new Promise(resolve => {finish = resolve;});
          };
          renderOverview();
          const original = analyze();
          const pending = original.events.click();
          renderOverview();
          const busy = [analyze().disabled,read().disabled,analyze().textContent];
          const second = original.events.click();
          const attemptedRead = read().events.click();
          finish({status:502,ok:false,text:async()=>JSON.stringify({ok:false})});
          await Promise.all([pending,second,attemptedRead]);
          const unlocked = [analyze().disabled,read().disabled];
          runAction = async () => {throw Error("synthetic");};
          await analyze().events.click();
          const feedback = flatten(elements.get("overview-hero")).map(el => el.textContent).join(" ");
          runAction = async () => ({message:"Test completato"});
          await analyze().events.click();
          const after = flatten(elements.get("overview-hero")).map(el => el.textContent).join(" ");
          process.stdout.write(JSON.stringify({calls,busy,unlocked,feedback,after}));
        """)
        self.assertEqual(result["calls"], [
            ["/api/alexa_surface_manager/action", {"service": "run_voice_ready_check", "data": {}}],
        ])
        self.assertEqual(result["busy"][:2], [True, True])
        self.assertIn("in corso", result["busy"][2])
        self.assertEqual(result["unlocked"], [False, False])
        self.assertIn("Analisi interrotta", result["feedback"])
        self.assertIn("Test completato", result["after"])
        self.assertNotIn("Analisi interrotta", result["after"])

    def test_recent_files_after_restart_are_history_even_with_complete_analysis(self):
        result = self.run_js("""
          const report = {available:true,generated_at:new Date(now-300000).toISOString(),
            observation:{status:"ok",ok:true}};
          const reports = {inventory:{...report,groups_complete:true,endpoints_complete:true,
            counts:{endpoints:2}},audit_alexa_to_ha:report,check_alexa_session:report};
          const setup = {inventory_current:false,session_current:false};
          const data = {reports, setup};
          const before = deriveOverviewStatus(data).level;
          reports.build_attention_report = {...report,data:{canonical:true,schema_version:2,
            complete:true,findings:[]},counts:{current_total:0,historical_total:0,informational_total:0}};
          const snapshot = () => [deriveOverviewStatus(data).level,inventoryMetric(data).tone,
            buildOverviewMetrics(data)[0].tone,functionalEvidence(data,"check_alexa_session").kind,
            functionalEvidence(data,"inventory").kind];
          const old = snapshot();
          setup.inventory_current = setup.session_current = true;
          process.stdout.write(JSON.stringify([before,old,snapshot()]));
        """)
        self.assertEqual(result, [
            "stale", ["stale", "warn", "warn", "stale", "stale"], ["ok", "ok", "ok", "fresh", "fresh"],
        ])

    def test_previous_session_does_not_hide_failed_or_partial_reports(self):
        result = self.run_js("""
          const report = {available:true, generated_at:new Date(now).toISOString()};
          const data = {setup:{inventory_current:false, session_current:false}, reports:{
            inventory:{...report, endpoints_complete:false},
            check_alexa_session:{...report, observation:{status:"error"}},
            audit_alexa_to_ha:{...report, observation:{status:"ok"}}}};
          process.stdout.write(JSON.stringify(Object.keys(data.reports).map(key=>functionalEvidence(data,key).kind)));
        """)
        self.assertEqual(result, ["partial", "failed", "stale"])

    def test_open_reports_and_browse_devices_without_forcing_touch_keyboard(self):
        result = self.run_js("""
          state.data = fixture.fresh;
          workspace.enabled = true;
          let coarse = true;
          const events = [];
          globalThis.Option = Element;
          globalThis.matchMedia = q=>({matches:coarse && q==="(pointer: coarse)"});
          globalThis.window = {scrollTo:opts=>events.push(opts.top)};
          setView = view => { state.view = view; events.push(view); };
          document.querySelector = () => ({focus:()=>events.push("nav")});
          document.getElementById("guided-search").focus = () => events.push("search");
          renderOverview();
          const more = flatten(elements.get("overview-hero")).find(b=>b.textContent.includes("Apri i report"));
          more.events.click();
          openWorkspaceView("devices");
          clearDeviceFilters();
          coarse = false;
          openWorkspaceView("devices");
          clearDeviceFilters();
          process.stdout.write(JSON.stringify(events));
        """)
        self.assertEqual(result, ["actions", 0, "nav", "dashboard", 0, "nav", "dashboard", 0, "search", "search"])

    def test_expired_comparison_and_failure_do_not_leave_dead_or_invisible_controls(self):
        result = self.run_js("""
          state.data = fixture.fresh;
          const inv = state.data.reports.inventory;
          Object.assign(inv,{revision:"test",groups_complete:true,endpoints_complete:true,
            counts:{endpoints:0,groups:0,members:0},data:{endpoints:[],groups:[],members:[]}});
          const calls = [];
          runAction = async name=>calls.push(name);
          renderOverview();
          const compare = () => flatten(elements.get("guided-start")).find(b=>b.id==="start-compare");
          Date.now = () => now + 86400000;
          await compare().events.click();
          const expired = [!!compare(),state.homeNotice];
          state.guidedSearch = "no matching device";
          buildRows();
          state.data.reports.inventory = {available:false,reason:"ERROR"};
          renderOverview();
          process.stdout.write(JSON.stringify([calls,expired,elements.get("device-browser").hidden,
            flatten(elements.get("overview-recs")).some(el=>el.textContent.includes("Lampada test"))]));
        """)
        self.assertEqual(result[0], [])
        self.assertFalse(result[1][0])
        self.assertIn("Rileggi", result[1][1])
        self.assertEqual(result[2:], [True, True])
