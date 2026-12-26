"""Concurrent tabs, cancelled requests and inconclusive device changes."""

import asyncio
import shutil
import unittest

import test_panel_device_change as fixture
import test_panel_selection_21 as selection


class ConcurrentDeviceChange(unittest.IsolatedAsyncioTestCase):
    setUp = fixture.DeviceChangeFlow.setUp
    inventory = fixture.DeviceChangeFlow.inventory
    write = fixture.DeviceChangeFlow.write
    call = fixture.DeviceChangeFlow.call
    propose = fixture.DeviceChangeFlow.propose
    preview = fixture.DeviceChangeFlow.preview

    async def hold_write(self, action):
        started, resume = asyncio.Event(), asyncio.Event()

        async def delayed(*args):
            started.set()
            await resume.wait()
            return self.write(*args)

        self.client._async_gql.side_effect = delayed
        task = asyncio.create_task(self.call(**action))
        self.addCleanup(resume.set)
        await asyncio.wait_for(started.wait(), 3)
        return task, resume

    async def test_other_tab_cannot_replay_or_interrupt_a_move(self):
        add, remove = await self.propose(self.move)
        first, second, finish = [await self.preview(a) for a in (add, add, remove)]
        task, resume = await self.hold_write(first)
        try:
            self.assertEqual((await self.call(**second))[0], 409)
            with self.assertRaisesRegex(fixture.fa.ServiceValidationError, "write_in_progress"):
                await self.hass.services.async_call(
                    fixture.fa.DOMAIN, "rename_endpoint",
                    dict(name="Example Lamp", new_name="Demo", execute=True), blocking=True,
                )
            self.assertEqual(self.client._async_gql.await_count, 1)
        finally:
            resume.set()
        self.assertEqual((await task)[0], 200)
        self.assertEqual(self.members, {"raw-a", "raw-b"})
        self.assertEqual((await self.call(**finish))[0], 200)
        self.assertEqual(self.members, {"raw-b"})
        self.assertEqual(self.client._async_gql.await_count, 2)

    async def test_cancellation_releases_write_guard_without_reviving_preview(self):
        action, = await self.propose(self.rename)
        first = await self.preview(action)
        task, resume = await self.hold_write(first)
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task
        resume.set()
        self.assertEqual((await self.call(**first))[0], 409)
        self.assertEqual((await self.call(**await self.preview(action)))[0], 200)
        self.assertEqual(self.items[0]["name"], "Studio Lamp")

    async def test_lost_reply_is_never_retried_or_exposed(self):
        action, = await self.propose(self.rename)
        first, second = await self.preview(action), await self.preview(action)
        self.client._async_gql.side_effect = TimeoutError("synthetic transport detail")
        status, response = await self.call(**first)
        self.assertEqual((status, response), (502, {"ok": False, "error": "action_unverified"}))
        for ticket in (first, second):
            self.assertEqual((await self.call(**ticket))[0], 409)
        self.assertEqual(self.client._async_gql.await_count, 1)

    async def test_session_expiring_at_write_stops_the_queue(self):
        action, = await self.propose(self.rename)
        for status, body in ((401, {}), (403, {}), (200, {"errors": [{"message": "Unauthorized"}]})):
            with self.subTest(status=status):
                self.client._async_gql.side_effect = None
                self.client._async_gql.return_value = {"ok": status == 200, "status": status, "body": body}
                result = await self.call(**await self.preview(action))
                self.assertEqual(result, (409, {"ok": False, "error": "alexa_session_expired"}))


@unittest.skipUnless(shutil.which("node"), "node not available")
class InterruptedQueue(unittest.TestCase):
    check_js = selection.QueueSelection.check_js

    @classmethod
    def setUpClass(cls):
        selection.QueueSelection.setUpClass()
        cls.bundle = selection.QueueSelection.bundle

    def test_tab_invalidates_open_confirmation_and_preserves_other_draft(self):
        self.check_js(r"""
          add(x);persistQueueState();preview(x);
          field("queue-execute-dialog").showModal();
          field("queue-confirm").value="EXECUTE";
          storage.set(QUEUE_STORAGE_KEY,JSON.stringify([y.selection]));
          assert(!queueMatches([x],true));
          assert(forgetOtherTabDraft());
          assert(!field("queue-execute-dialog").open);
          assert.equal(field("queue-confirm").value,"");
          assert.equal(queuePreviews.size,0);
          reconcileQueueWithPlanRows();
          assert.deepEqual(selected(),[]);
          assert.deepEqual(stored(),[y.selection]);
          loadQueueState();reconcileQueueWithPlanRows();
          assert.deepEqual(selected(),[y.selection]);
        """)

    def test_reload_during_send_does_not_restore_submitted_selection(self):
        self.check_js(r"""
          globalThis.sessionStorage=localStorage;
          add(x);persistQueueState();preview(x);
          startQueueSubmission();
          assert.deepEqual(stored(),[]);
          assert.equal(storage.get(QUEUE_SENDING_KEY),"1");
          sendingQueue=false;
          loadQueueState();reconcileQueueWithPlanRows();
          assert.deepEqual(selected(),[]);
          assert.equal(queuePreviews.size,0);
          assert.match(state.interruptedQueue,/Invio interrotto/);
          // A failed startup or second reload must not erase the warning.
          assert.equal(storage.get(QUEUE_SENDING_KEY),"1");
          loadQueueState();reconcileQueueWithPlanRows();
          assert.match(state.interruptedQueue,/Invio interrotto/);
          assert.deepEqual(selected(),[]);
          setStatus = ()=>{};
          let complete = false;
          authFetch = async () => ({ok:true,text:async()=>JSON.stringify({
            ok:true, report_file:"read.json",report_revision:complete?"b":"a"
          })});
          loadData = async () => {
            state.data.reports.inventory = {
              available:true, generated_at:new Date().toISOString(), file:"read.json",revision:complete?"b":"a",
              groups_complete:complete,endpoints_complete:true,counts:{endpoints:0,groups:0,members:0},
              data:{endpoints:[],groups:[],members:[]}
            };
          };
          await runAction("refresh_inventory");
          assert.equal(storage.get(QUEUE_SENDING_KEY),"1");
          complete=true;
          await runAction("refresh_inventory");
          assert(!storage.has(QUEUE_SENDING_KEY));
          assert.equal(state.interruptedQueue,"");
        """)
