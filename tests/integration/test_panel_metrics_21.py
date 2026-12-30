"""Panel counts, failure isolation and pagination with synthetic reports."""

import json
import os
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import AsyncMock

import test_panel_canonical_attention as canonical
from test_c3_confirm_gating import FakeCall, FakeHass, fa
from test_panel_bound_preview import Request, View, panel
from test_panel_inventory_pages import inventory, PageView


class InventoryEvidence(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.path = self.directory / "inventory_20261020_125000.json"
        self.path.write_text(json.dumps(inventory(0)), encoding="utf-8")

    def test_partial_or_malformed_inventory_cannot_confirm_zero(self):
        for changed in ({"complete": False}, {"ok": False}, {"endpoints": [{}]},
                        {"counts": {"endpoints": False}}, {"endpoints": None}):
            self.path.write_text(json.dumps({**inventory(0), **changed}), encoding="utf-8")
            report = panel._load_panel_data(self.directory, {})["reports"]["inventory"]
            self.assertFalse(report["endpoints_complete"], changed)

    def test_failed_workflow_keeps_session_evidence_and_unavailable_inventory_history(self):
        session = self.directory / "check_alexa_session_20261020_125000.json"
        session.write_text(json.dumps({"status": "error", "ok": False, "counts": {"errors": 1}}))
        workflow = self.directory / "run_voice_ready_check_20261020_125005.json"
        workflow.write_text(json.dumps({"results": [
            {"service": "check_alexa_session", "status": "ERROR", "failure_kind": "report_error"},
            {"service": "refresh_inventory", "status": "FAILED"},
        ]}))
        stamp = workflow.stat().st_mtime_ns + 1_000_000_000
        os.utime(workflow, ns=(stamp, stamp))
        reports = panel._load_panel_data(self.directory, {})["reports"]
        self.assertFalse(reports["check_alexa_session"]["observation"]["ok"])
        self.assertFalse(reports["inventory"]["available"])
        self.assertNotIn("data", reports["inventory"])
        self.assertEqual(len(reports["inventory"]["history"]), 1)
        os.utime(self.path, ns=(stamp, stamp + 1_000_000_000))
        self.assertTrue(panel._load_panel_data(self.directory, {})["reports"]["inventory"]["available"])
        self.path.unlink()
        self.assertEqual(panel._load_panel_data(self.directory, {})["reports"]["inventory"]["reason"], "FAILED")

    async def test_unlinked_cloud_reads_return_setup_error_and_preserve_history(self):
        hass = FakeHass(str(self.directory))
        client = fa.AlexaCloudClient(hass)
        hass.data[fa.DOMAIN].update({
            panel.DATA_CLIENT: client, panel.CONF_OUTPUT_DIR: ".", panel.DATA_PANEL_REGISTERED: True,
        })
        fa._async_register_services(hass)

        async def route(domain, service, data, blocking):
            await hass.services.handlers[service](FakeCall(data))

        hass.services.async_call = route
        request = Request(hass_user=SimpleNamespace(is_admin=True, is_active=True))
        request.app = {"hass": hass}
        request.query = {}
        original = self.path.read_bytes()
        for service in ("refresh_inventory", "audit_alexa_yaml"):
            with self.subTest(service=service):
                with self.assertRaisesRegex(panel.ServiceValidationError, "reconfigure"):
                    await route(fa.DOMAIN, service, {}, True)
                request.payload = {"service": service}
                self.assertEqual(await View().post(request), (400, {"ok": False, "error": "alexa_session_expired"}))
                self.assertEqual(self.path.read_bytes(), original)
        self.assertEqual(list(self.directory.iterdir()), [self.path])

    async def test_standalone_failure_masks_previous_inventory_until_new_success(self):
        hass = FakeHass(str(self.directory))
        client = fa.AlexaCloudClient(hass)
        client.async_fetch_inventory = AsyncMock(side_effect=[TimeoutError("synthetic"), inventory(0)])
        hass.data[fa.DOMAIN].update({
            panel.DATA_CLIENT: client, panel.CONF_OUTPUT_DIR: ".", panel.DATA_PANEL_REGISTERED: True,
        })
        fa._async_register_services(hass)

        async def route(domain, service, data, blocking):
            await hass.services.handlers[service](FakeCall(data))

        hass.services.async_call = route
        request = Request(hass_user=SimpleNamespace(is_admin=True, is_active=True))
        request.app = {"hass": hass}
        request.payload = {"service": "refresh_inventory"}
        request.query = {}
        original = self.path.read_bytes()
        first = (await PageView().get(request))[1]["reports"]["inventory"]
        self.assertTrue(first["available"])
        self.assertEqual(await View().post(request), (502, {"ok": False, "error": "inventory_read_failed"}))
        hidden = (await PageView().get(request))[1]["reports"]["inventory"]
        self.assertEqual(hidden, {"available": False, "reason": "ERROR", "history": first["history"]})
        request.query = {"file": self.path.name, "revision": first["revision"], "inventory_page": "0"}
        self.assertEqual((await PageView().get(request))[0], 409)
        request.query = {}
        self.assertEqual((await View().post(request))[0], 200)
        current = (await PageView().get(request))[1]["reports"]["inventory"]
        self.assertTrue(current["available"])
        self.assertEqual(current["counts"]["endpoints"], 0)
        self.assertEqual(self.path.read_bytes(), original)


class MetricPresentation(unittest.TestCase):
    """Reuse the synthetic DOM without rediscovering the canonical suite."""

    @classmethod
    def setUpClass(cls):
        canonical.CanonicalAttentionPanel.setUpClass.__func__(cls)

    run_js = canonical.CanonicalAttentionPanel.run_js

    def test_session_probe_never_means_empty_inventory(self):
        result = self.run_js("""
          const empty=report({}, {endpoints:0}, {endpoints_complete:true,groups_complete:true});
          const session={summary:{alexa_session_counts:{endpoints:0}},
            reports:{check_alexa_session:{available:false,reason:"ERROR"}}};
          const rows=[session,{reports:{inventory:empty}},
            {reports:{inventory:{...empty,groups_complete:false}}},
            {reports:{inventory:{...empty,counts:{endpoints:7},generated_at:"2026-10-10T01:00:00Z"}}},
            {reports:{inventory:{available:false,history:[{counts:{endpoints:3}}],reason:"ERROR"},
              build_attention_report:canonical([])}}];
          process.stdout.write(JSON.stringify(rows.map(data=>buildOverviewMetrics(data).at(-1))));
        """)
        self.assertEqual([r["value"] for r in result], ["—", 0, "—", 7, "—"])
        self.assertEqual([r["tone"] for r in result], ["warn", "ok", "warn", "warn", "warn"])
        self.assertIn("non letto", result[0]["label"])
        self.assertIn("storico", result[-1]["label"])

    def test_native_scope_does_not_depend_on_translated_labels(self):
        result = self.run_js("""
          state.data={reports:{build_native_readiness_report:report({}, {ready:20,directive_handlers_todo:3}),
            build_native_dispatch_dry_run:report({}, {ready:7}),audit_alexa_yaml:report({}, {warnings:5})}};
          function read(view){
            state.view=view;renderInsightSummary();
            return elements.get('insight-summary').children.map(item=>
              [item.children[0].textContent,item.children[1].textContent,item.className]);
          }
          process.stdout.write(JSON.stringify([read('native'),read('inventory'),read('yaml')]));
        """)
        native, combined, yaml = result
        self.assertEqual([r[1] for r in native], [20, 3, 7])
        self.assertIn("da implementare", native[1][0])
        self.assertIn("warn", native[1][2])
        self.assertTrue(all(row in combined and row not in yaml for row in native))

    def test_newest_first_and_every_loaded_version_reachable(self):
        result = self.run_js("""
          document.querySelectorAll=()=>[];
          const reports={};
          for(let i=0;i<21;i++){
            const entries=Array.from({length:8},(_,j)=>({
              file:'revision_'+i+'_'+j+'.json',path:'mock_'+i+'_'+j,
              generated_at:new Date(Date.now()-(20-i)*60000+j*1000).toISOString()
            }));
            reports[i===4?'inventory':'type_'+i]={history:entries};
          }
          state.data={reports};
          buildHistoryRows();renderHistoryRows();
          const body=elements.get("history-rows");
          const visible=()=>flatten(body).filter(n=>n.tagName==='code'&&n.textContent.endsWith('.json')).map(n=>n.textContent);
          const first=visible();
          const click=label=>flatten(body).find(n=>n.tagName==='button' && n.textContent.startsWith(label)).events.click();
          click('Sfoglia tutti');
          const files=visible();
          for(let i=1;i<7;i++){click('Successivi');files.push(...visible())}
          click('Precedenti');
          const previous=visible();
          click('Mostra meno');
          process.stdout.write(JSON.stringify({first,files,previous,again:visible(),
            before:state.historyRows.find(r=>r.path==='mock_4_7').previousPath,
            newest:state.inventoryHistory[0].path}));
        """)
        expected = [f"revision_{i}_{j}.json" for i in reversed(range(21)) for j in reversed(range(8))]
        self.assertEqual(result["first"], expected[:5])
        self.assertEqual(result["files"], expected)
        self.assertEqual(result["previous"], expected[125:150])
        self.assertEqual(result["again"], expected[:5])
        self.assertEqual((result["before"], result["newest"]), ("mock_4_6", "mock_4_7"))

    def test_failed_refresh_immediately_invalidates_editor(self):
        result = self.run_js("""
          const empty=report({endpoints:[],groups:[],members:[]},{endpoints:0,groups:0,members:0},
            {revision:"mock",endpoints_complete:true,groups_complete:true,history:[{file:'mock.json'}]});
          state.data={reports:{inventory:empty}};
          const wasUsable=!!deviceInventory();
          authFetch=async()=>({ok:false,status:502,text:async()=>'{"error":"inventory_read_failed"}'});
          render=()=>{};setStatus=()=>{};
          const reply=await runAction("refresh_inventory");
          process.stdout.write(JSON.stringify([wasUsable,deviceInventory(),inventoryMetric(state.data),
            state.data.reports.inventory.history,reply.message]));
        """)
        self.assertEqual(result[:2], [True, None])
        self.assertEqual(result[2]["value"], "—")
        self.assertEqual(result[3], [{"file": "mock.json"}])
        self.assertIn("Inventario non letto", result[4])
