"""Offline UX regression cases for the queue's real panel functions."""

import runpy
import shutil
import subprocess
import unittest

from asm_test_paths import COMPONENT


@unittest.skipUnless(shutil.which("node"), "node not available")
class QueueReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        bundle = runpy.run_path(str(COMPONENT / "panel_js.py"))["PANEL_JS"]
        cls.js = bundle[:bundle.index('    document.querySelectorAll("[data-open-expert]")')]

    def check_js(self, checks):
        setup = r"""
        const assert = require("node:assert/strict");
        let focused, timer = null, now = Date.parse("2026-01-01T10:00:00Z");
        Date.now = () => now;
        const setTimeout = (fn, delay) => timer = {fn, delay};
        const clearTimeout = () => { timer = null; };
        const fields = {};
        const field = name => fields[name] ??= {value:"", focus(){focused=name;}, scrollIntoView(){}};
        const document = {getElementById:field};
        setView = setStatus = renderApprovalWizard = renderApprovalDetails = renderRenameReview = renderDeviceReview = ()=>{};
        const source = {available:true,generated_at:new Date(now).toISOString(),
          file:"synthetic.json",revision:"a".repeat(64),
          data:{safe_actions:[{service:"rename_endpoint",data:{name:"Test A",new_name:"Test B"}}]}};
        state.data = {reports:{build_room_sync_plan:source}};
        buildPlanRows();
        const entry = queuePayload(state.planRows[0]);
        const ticket = {observed:true,operation_ok:true,outcome:"preview",preview_token:"fictional-ticket"};
        const confirm = field("queue-confirm"), controls = field("execute-controls");
        const select = a => state.selectedActions = new Map([[a.id,a]]);
        """
        script = self.js + setup + "\n(async()=>{\n" + checks + "\n})().catch(err=>{console.error(err);process.exitCode=1;});"
        result = subprocess.run(["node", "-"], input=script, capture_output=True,
                                text=True, encoding="utf-8", timeout=15)
        self.assertEqual(result.returncode, 0, result.stderr[-2500:])

    def test_review_focus_requires_an_executable_preview(self):
        self.check_js(r"""
        openQueueReview();
        assert.equal(focused,"queue-status");
        assert.ok(controls.hidden && !controls.open && confirm.disabled);
        select({...entry,service:"apply_alexa_yaml_plan",executeAllowed:false,
          data:{report_path:"synthetic.json",actions:[{}]}});
        openQueueReview();
        assert.equal(focused,"queue-build-approved-yaml-plan");
        assert.ok(controls.hidden && !controls.open && confirm.disabled);
        select({...entry,service:"build_approved_policy_plan",executeAllowed:false,
          data:{report_path:"synthetic.json",entries:[{}]}});
        openQueueReview();
        assert.equal(focused,"queue-build-approved-policy-plan");
        assert.ok(controls.hidden && !controls.open && confirm.disabled);
        select(entry);
        openQueueReview();
        assert.equal(focused,"queue-dry-run");
        assert.ok(!controls.open && confirm.disabled);
        assert.ok(rememberPreview(entry,ticket));
        openQueueReview();
        assert.equal(focused,"queue-confirm");
        assert.ok(controls.open && !confirm.disabled);
        """)

    def test_expiry_cancels_confirmation_and_preserves_selection(self):
        self.check_js(r"""
        select(entry);
        assert.ok(rememberPreview(entry,{...ticket,requestedAt:now-6000}));
        openQueueReview();
        assert.equal(timer.delay,294000);
        confirm.value="EXECUTE";
        const dialog = field("queue-execute-dialog");
        Object.assign(dialog,{open:true, close(value){assert.equal(value,"cancel");this.open=false;}});
        now += timer.delay;
        timer.fn();
        assert.ok(!dialog.open && !controls.open && confirm.disabled && field("queue-execute").disabled);
        assert.equal(confirm.value,"");
        assert.match(field("queue-status").textContent,/scaduta/);
        assert.equal(timer,null);
        assert.equal(state.selectedActions.get(entry.id),entry);
        assert.equal(validQueuePreview(entry),null);
        assert.equal(queueMatches([entry],true),false);
        assert.ok(rememberPreview(entry,ticket));
        openQueueReview();
        assert.ok(controls.open && !confirm.disabled);
        assert.equal(confirm.value,"");
        """)

    def test_source_age_can_shorten_a_preview_and_wake_up_invalidates_it(self):
        self.check_js(r"""
        source.generated_at = new Date(now - 86400000 + 23000).toISOString();
        select(entry);
        assert.ok(rememberPreview(entry,ticket));
        openQueueReview();
        assert.equal(timer.delay,23000);
        now += 24000;
        refreshQueueExpiry();
        assert.ok(field("queue-execute").disabled && !controls.open);
        assert.match(field("queue-status").textContent,/scaduta/);
        now -= 24000;
        assert.equal(validQueuePreview(entry),null);
        """)

    def test_read_only_recheck_shows_both_rooms_without_authorizing_retry(self):
        self.check_js(r"""
        const move = {label:"Test A",from:"Test X",to:"Test Y",sourceMask:"sha1:000000000001",groupMask:"sha1:000000000002",endpointMask:"sha1:000000000003",
          outcome:"unknown",ok:false,skipped:true};
        state.lastQueueResult = {execute:true,moves:[move],results:[]};
        const calls=[];
        runAction = async service=>{
          calls.push(service);
          const revision=String(calls.length);
          const rooms = calls.length===1 ? [move.sourceMask,move.groupMask] : [move.groupMask];
          state.data.reports.inventory={available:true,revision,file:revision+".json",
            generated_at:new Date(now).toISOString(),groups_complete:true,endpoints_complete:true,
            counts:{endpoints:1,groups:2,members:rooms.length},data:{
              endpoints:[{name:"Test A",endpoint_id_masked:move.endpointMask}],
              groups:[{name:"Test X",group_id_masked:move.sourceMask,member_count:rooms.length-1},
                {name:"Test Y",group_id_masked:move.groupMask,member_count:1}],
              members:rooms.map(group_id_masked=>({member_id_masked:move.endpointMask,group_id_masked}))}};
          return {ok:true,observed:true,operation_ok:true,report_revision:revision};
        };
        renderQueueMoves();
        assert.ok(!field("queue-check-rooms").hidden);
        assert.match(field("queue-move-result").textContent,/non ha inviato la rimozione/);
        await recheckQueueMoves();
        assert.deepEqual(calls,["refresh_inventory"]);
        assert.match(field("queue-move-result").textContent,/entrambe le stanze/);
        await recheckQueueMoves();
        assert.deepEqual(calls,["refresh_inventory","refresh_inventory"]);
        assert.match(field("queue-move-result").textContent,/Esito iniziale incerto. Stato attuale verificato/);
        assert.equal(field("queue-check-rooms").hidden,true);
        await recheckQueueMoves();
        assert.equal(calls.length,2);
        assert.equal(move.membership,"destination");
        const second = {...move, label:"Test B",membership:"both",endpointMask:"sha1:000000000004"};
        state.lastQueueResult.moves.push(second);
        await recheckQueueMoves();
        assert.equal(calls.length,3);
        assert.equal(move.membership,"destination");
        assert.equal(second.membership,undefined);
        assert.equal(move.ok,false);
        assert.equal(state.selectedActions.size,0);
        assert.equal(queuePreviews.size,0);
        """)
