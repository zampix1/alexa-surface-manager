"""First access and interrupted changes, with an offline browser DOM."""

import unittest

import test_panel_guided_workflow as guided


class PanelRecovery(unittest.TestCase):
    run_js = guided.GuidedPanelBehaviour.run_js

    @classmethod
    def setUpClass(cls):
        guided.GuidedPanelBehaviour.setUpClass()
        cls.bundle = guided.GuidedPanelBehaviour.bundle

    def test_bad_first_response_only_offers_a_read_only_retry(self):
        results = self.run_js("""
          const el = id => document.getElementById(id);
          const calls = [];
          const retry = el("panel-retry");
          document.body = {removeAttribute:name=>calls.push(name)};
          document.querySelector = ()=>null;
          el("workspace-toggle").focus = ()=>{};
          const before = state.data = {reports:{previous:{}}};
          const cases = [];
          for (const [status,text] of [[401,""],[403,""],[404,""],[409,"private"],[503,"private"],
              [200,"<html>private</html>"],[200,"null"],[200,'{"reports":[]}'],[200,""]]) {
            authFetch = async (path,options) => {
              calls.push([path,options.method || "GET"]);
              return {ok:status===200,status,text:async()=>text};
            };
            await Promise.all([openPanel(),openPanel()]);
            cases.push([retry.hidden,retry.disabled,el("panel-start-help").textContent,state.data===before]);
          }
          render = buildRows = buildInsightRows = buildSyncRows = buildPlanRows = buildApplyRows =
            buildHistoryRows = reconcileQueueWithPlanRows = ()=>{};
          authFetch = async()=>({ok:true,text:async()=>'{"reports":{},"summary":{}}'});
          await openPanel();
          process.stdout.write(JSON.stringify({cases,calls,ready:el("panel-start").hidden}));
        """)
        self.assertTrue(results["ready"])
        self.assertEqual(results["calls"], [["/api/alexa_surface_manager/panel-data", "GET"]] * 9 + ["data-starting"])
        for hidden, disabled, message, preserved in results["cases"]:
            self.assertFalse(hidden or disabled)
            self.assertTrue(preserved)
            self.assertNotRegex(message, r"Error|private|Token")
        self.assertIn("Accedi", results["cases"][0][2])
        self.assertIn("amministratore", results["cases"][1][2])
        self.assertIn("integrazione", results["cases"][2][2])
        self.assertIn("cartella dei report", results["cases"][3][2])

    def test_stalled_open_aborts_and_restores_the_retry_button(self):
        results = self.run_js("""
          const el = id => document.getElementById(id);
          let abort, timeout, cleared = false;
          globalThis.setTimeout = (callback,delay)=>{abort=callback;timeout=delay;return 42;};
          globalThis.clearTimeout = id=>{cleared=id===42;};
          authFetch = (_, {signal})=>new Promise((resolve,reject)=>{
            signal.addEventListener("abort",()=>reject(new Error("private")));
          });
          const pending = openPanel();
          const busy = el("panel-retry").disabled;
          abort();
          await pending;
          process.stdout.write(JSON.stringify([timeout,busy,cleared,el("panel-retry").disabled,
            el("panel-retry").hidden,el("panel-start-help").textContent]));
        """)
        self.assertEqual(results[:5], [20000, True, True, False, False])
        self.assertIn("connessione", results[5])
        self.assertNotIn("private", results[5])

    def test_previous_success_cannot_skip_authentication_after_inventory_failure(self):
        results = self.run_js("""
          state.data={setup:{amp:"loaded",session:"ok",session_current:true},reports:{
            check_alexa_session:{available:true,generated_at:new Date(now).toISOString(),
              observation:{ok:true,status:"ok"}},
            inventory:{available:false,reason:"ERROR"}
          }};
          renderGuidedWorklist = ()=>{};
          const calls=[];
          runAction=async name=>{
            calls.push(name);
            return {observed:false,error:"ha_session_expired"};
          };
          const tested=homeConnection().tested;
          await readHome(false);
          process.stdout.write(JSON.stringify([tested,calls,state.homeNotice]));
        """)
        self.assertEqual(results[:2], [False, ["check_alexa_session"]])
        self.assertIn("Home Assistant", results[2])
        self.assertNotIn("Alexa Media Player", results[2])

    def test_device_recheck_never_replays_a_lost_write_or_rewrites_its_receipt(self):
        results = self.run_js("""
          const output=[];
          const room={name:"Studio",group_id_masked:"sha1:000000000002"};
          const endpoint={name:"Lampada",endpoint_id_masked:"sha1:000000000001"};
          for(const operation of ["rename","add","remove"]){
            const change={operation,endpoint,...(operation==="rename"?{new_name:"Lettura"}:
              operation==="add"?{destination:room}:{source:room})};
            const action={id:"one",service:"test",deviceChange:change};
            const row={action,ok:false,error:"action_unverified",outcome:"unknown"};
            state.lastQueueResult={execute:true,results:[row],moves:[]};
            const calls=[];
            let historical=true;
            runAction=async service=>{
              calls.push(service);
              const members=operation==="add"?[{member_id_masked:endpoint.endpoint_id_masked,
                group_id_masked:room.group_id_masked}]:[];
              const revision=String(calls.length);
              state.data={setup:{inventory_current:!historical},reports:{inventory:{
                available:true,revision,generated_at:new Date(now).toISOString(),
                groups_complete:true,endpoints_complete:true,counts:{endpoints:1,groups:1,members:members.length},
                data:{members,groups:[{...room,member_count:members.length}],
                  endpoints:[{...endpoint,name:change.new_name||endpoint.name}]}
              }}};
              return {ok:true,observed:true,operation_ok:true,report_revision:revision};
            };
            await recheckQueueMoves();
            const wasHistorical=!!row.readback;
            const prompt=flatten(deviceField("review")).map(el=>el.textContent).join(" ");
            historical=false;
            await Promise.all([recheckQueueMoves(),recheckQueueMoves()]);
            await recheckQueueMoves();
            const text=flatten(deviceField("review")).map(el=>el.textContent).join(" ");
            const event=activityEvents().find(e=>e.title==="Ultima esecuzione della coda");
            output.push({calls,wasHistorical,prompt,verified:row.readback,ok:row.ok,error:row.error,
              text,label:event.label,hidden:document.getElementById("queue-check-rooms").hidden});
          }
          process.stdout.write(JSON.stringify(output));
        """)
        self.assertEqual(len(results), 3)
        for row in results:
            self.assertEqual(row["calls"], ["refresh_inventory"] * 2)
            self.assertFalse(row["wasHistorical"] or row["ok"])
            self.assertIn("Ricontrolla il dispositivo", row["prompt"])
            self.assertTrue(row["verified"] and row["hidden"])
            self.assertEqual(row["error"], "action_unverified")
            self.assertIn("Non ripetere", row["text"])
            self.assertNotIn("Verificato su Alexa", row["text"])
            self.assertEqual(row["label"], "Stato ricontrollato")
