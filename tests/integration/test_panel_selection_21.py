"""Selection scope and complete queue review with a synthetic DOM and reports."""

import runpy
import shutil
import subprocess
import unittest

from asm_test_paths import COMPONENT


@unittest.skipUnless(shutil.which("node"), "node not available")
class QueueSelection(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        source = runpy.run_path(str(COMPONENT / "panel_js.py"))["PANEL_JS"]
        cls.bundle = source[:source.index('    document.querySelectorAll("[data-open-expert]")')]

    def check_js(self, scenario):
        harness = r"""
        const assert = require("node:assert/strict");
        class Element extends EventTarget {
          children = [];
          textContent = "";
          append(...nodes) {this.children.push(...nodes);}
          appendChild(node) {this.children.push(node);}
          replaceChildren() {this.children=[];}
          click() {if (!this.disabled) this.dispatchEvent(new Event("click"));}
          showModal() {this.open=true;}
          close() {this.open=false; this.dispatchEvent(new Event("close"));}
          focus() {this.focused=true;}
          setAttribute() {}
        }
        const controls = new Map();
        const field = id => {
          if (!controls.has(id)) controls.set(id, new Element());
          return controls.get(id);
        };
        const document = {getElementById:field, createElement:()=>new Element()};
        const storage = new Map();
        const localStorage = {getItem:k=>storage.get(k), setItem:(k,v)=>storage.set(k,v),
          removeItem:k=>storage.delete(k)};
        const report = data=>({available:true,file:"proposal.json",revision:"a".repeat(64),
          generated_at:new Date().toISOString(),data});
        const rename = (_,i)=>({service:"rename_endpoint",
          data:{entity_id:"light.fixture_"+i,name:"Fixture "+i,expected_current_name:"Fixture "+i,new_name:"New "+i}});
        const proposals = Array.from({length:15},rename);
        state.data={reports:{inventory:report({}),audit_alexa_to_ha:report({}),
          build_room_sync_plan:report({manual_review_actions:proposals})}};
        state.view="actions";
        buildPlanRows();
        const [x,y,z]=state.planRows.map(queuePayload);
        const preview = a=>rememberPreview(a,{observed:true,outcome:"preview",operation_ok:true,preview_token:"ticket"});
        const selected = ()=>Array.from(state.selectedActions.values(),a=>a.selection);
        const stored = ()=>JSON.parse(storage.get(QUEUE_STORAGE_KEY));
        const add = a=>state.selectedActions.set(a.id,a);
        render = renderActionQueue = renderPlanSummary = ()=>{};
        """
        script = self.bundle + harness + "\n(async()=>{\n" + scenario + """
        })().catch(error=>{console.error(error);process.exitCode=1;});
        """
        result = subprocess.run(
            ["node", "-"], input=script, capture_output=True, text=True, encoding="utf-8", timeout=30
        )
        self.assertEqual(result.returncode, 0, result.stderr[-2500:])

    def test_select_shown_and_all_filtered_have_distinct_scopes(self):
        self.check_js("""
          const drawn=[];
          appendPlanRow=(_,row)=>drawn.push(row.id);
          renderPlanRows();
          assert.equal(drawn.length,5);
          assert.match(field("queue-select-visible").textContent,/5/);
          assert.match(field("queue-select-filtered").textContent,/15/);
          field("queue-confirm").value="EXECUTE";
          selectPlanRows(false);
          assert.deepEqual([...state.selectedActions.keys()],drawn);
          assert.equal(field("queue-confirm").value,"");
          selectPlanRows(true);
          assert.equal(selected().length,15);
          state.selectedActions.clear();
          state.planGroupExpanded.advanced=true;
          renderPlanRows();
          assert.ok(field("queue-select-filtered").hidden);
          selectPlanRows(false);
          assert.equal(selected().length,15);
          state.selectedActions.clear();
          state.planFilter="linked";
          state.linkedPlanIds=[x.id,z.id];
          selectPlanRows(true);
          assert.deepEqual(selected(),[x.selection,z.selection]);
        """)

    def test_multiple_collapsed_groups_blocked_rows_and_busy_edits(self):
        self.check_js("""
          state.planFilter="all";
          const p=state.data.reports.build_room_sync_plan.data;
          p.safe_actions=Array.from({length:8},(_,i)=>rename(null,20+i));
          p.blocked_actions=[rename(null,90)];
          buildPlanRows();
          selectPlanRows(false);
          assert.equal(selected().length,10);
          state.planGroupExpanded.rooms=true;
          selectPlanRows(false);
          assert.equal(selected().length,13);
          selectPlanRows(true);
          assert.equal(selected().length,23);
          const input=queueCell(state.planRows[0]).children[0];
          queueBusy=true;
          input.checked=false;
          input.dispatchEvent(new Event("change"));
          assert.ok(input.checked);
          assert.equal(selected().length,23);
          state.selectedActions.clear();
          selectPlanRows(true);
          assert.equal(selected().length,0);
        """)

    def test_guided_single_scope_preserves_draft_and_requires_new_confirmation(self):
        self.check_js("""
          add(y);
          preview(x);
          preview(y);
          field("queue-confirm").value="EXECUTE";
          assert.ok(prepareGuidedQueue(x,[y],true));
          assert.deepEqual(selected(),[x.selection]);
          assert.deepEqual(stored(),[y.selection]);
          assert.equal(field("queue-confirm").value,"");
          selectPlanRows(true);
          assert.deepEqual(selected(),[x.selection]);
          state.selectedActions.clear();
          restoreHeldSelections();
          assert.deepEqual(selected(),[y.selection]);
          assert.equal(validQueuePreview(y),null);
          preview(x);
          assert.ok(prepareGuidedQueue(x,[y],true));
          loadQueueState();
          reconcileQueueWithPlanRows();
          assert.deepEqual(selected(),[y.selection]);
          assert.equal(validQueuePreview(x),null);
        """)

    def test_guided_joint_review_checks_selection_and_preview_again(self):
        self.check_js("""
          add(y);
          preview(x);
          renderGuidedWorklist=()=>{};
          add(z);
          assert.equal(prepareGuidedQueue(x,[y],false),false);
          assert.deepEqual(selected(),[y.selection,z.selection]);
          state.selectedActions.delete(z.id);
          queuePreviews.clear();
          assert.equal(prepareGuidedQueue(x,[y],false),false);
          preview(x);
          assert.ok(prepareGuidedQueue(x,[y],false));
          assert.deepEqual(selected(),[y.selection,x.selection]);
          assert.deepEqual(stored(),selected());
          assert.equal(state.heldSelections.length,0);
          const from = {...x,service:"remove_endpoint_from_group"};
          const to = {...x,service:"add_endpoint_to_group"};
          assert.ok(guidedQueueLinked(from,[to]));
          assert.ok(guidedQueueLinked(to,[from]));
          assert.equal(guidedQueueLinked(from,[y]),false);
        """)

    def test_guided_choices_identify_existing_draft_and_only_queue_on_explicit_click(self):
        self.check_js("""
          add(y);
          preview(x);
          state.guidedPreview={id:x.id,verified:true,at:Date.now()};
          state.guidedSelection=buildGuidedItems(state,state.data).find(i=>i.plans.some(p=>p.id===x.id)).id;
          let reviews=0; openQueueReview=()=>reviews++;
          renderGuidedWorklist();
          const flat = n=>[n,...n.children.flatMap(flat)];
          const nodes=flat(field("overview-recs"));
          assert.ok(nodes.some(n=>n.textContent.includes("light.fixture_1")));
          assert.ok(nodes.some(n=>n.textContent.startsWith("Rivedi insieme")));
          assert.deepEqual(selected(),[y.selection]);
          nodes.find(n=>n.textContent.startsWith("Rivedi solo")).click();
          assert.equal(reviews,1);
          assert.deepEqual(selected(),[x.selection]);
          assert.deepEqual(stored(),[y.selection]);
        """)

    def test_review_lists_every_target_and_only_positive_click_can_confirm(self):
        self.check_js("""
          const actions=state.planRows.map(queuePayload);
          const dialog=field("queue-execute-dialog");
          const list=field("queue-execute-list");
          let answer=confirmQueueExecute(actions);
          assert.equal(list.children.length,15);
          for (const [i,row] of list.children.entries())
            assert.ok(row.textContent.endsWith("light.fixture_"+i));
          field("queue-execute-cancel").click();
          assert.equal(await answer,false);
          answer=confirmQueueExecute([x]);
          assert.equal(list.children.length,1);
          dialog.returnValue="confirm";
          dialog.close();
          assert.equal(await answer,false);
          answer=confirmQueueExecute([x]);
          field("queue-execute-confirm").click();
          assert.equal(await answer,true);
          dialog.showModal=undefined;
          await assert.rejects(confirmQueueExecute(actions),/browser/);
        """)
