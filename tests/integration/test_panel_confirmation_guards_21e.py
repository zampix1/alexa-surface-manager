"""Exercise the real queue, modal and request builder with synthetic reports."""

import shutil
import unittest

import test_panel_selection_21 as selection


@unittest.skipUnless(shutil.which("node"), "node not available")
class QueueConfirmationGuards(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        selection.QueueSelection.setUpClass()
        cls.bundle = selection.QueueSelection.bundle

    def check_queue(self, scenario):
        selection.QueueSelection.check_js(self, r"""
          // A pending modal promise alone would let Node exit successfully.
          let completed = false;
          process.once("beforeExit", () => assert.ok(completed, "Queue did not settle"));
          const input = field("queue-confirm"), dialog = field("queue-execute-dialog");
          const accept = field("queue-execute-confirm"), cancel = field("queue-execute-cancel");
          const requests = [];
          renderDeviceEditor = () => {};
          loadData = async () => {};
          authFetch = async (_, options) => {
            requests.push(JSON.parse(options.body));
            return {ok:true, text:async () => JSON.stringify({
              ok:true, report_file:"unobserved.json", preview_token:"unverified"
            })};
          };
          add(x);
          assert.ok(preview(x));
          const review = () => {
            input.value = "EXECUTE";
            const pending = runQueuedActions(true);
            assert.ok(dialog.open && queueBusy);
            assert.ok(cancel.focused);
            assert.equal(requests.length, 0);
            return pending;
          };
          const checkClosed = () => {
            assert.ok(!dialog.open && !queueBusy);
            assert.equal(input.value, "");
          };
        """ + scenario + "\ncompleted = true;")

    def test_exact_word_and_positive_click_are_both_required(self):
        self.check_queue(r"""
          for (const word of ["", "execute", "EXECUT", "EXECUTE!"]) {
            input.value = word;
            await runQueuedActions(true);
            checkClosed();
          }
          for (const dismiss of [
            () => cancel.click(),
            () => dialog.dispatchEvent(new Event("cancel", {cancelable:true})),
            () => { dialog.returnValue = "confirm"; dialog.close(); }
          ]) {
            const pending = review();
            dismiss();
            accept.click();
            await pending;
            checkClosed();
            assert.deepEqual(selected(), [x.selection]);
            assert.ok(validQueuePreview(x));
          }
          assert.deepEqual(requests, []);
        """)

    def test_changes_during_final_review_prevent_dispatch(self):
        self.check_queue(r"""
          assert.ok(preview(y));
          for (const change of [
            () => { input.value = ""; },
            () => { state.selectedActions.clear(); add(y); },
            () => { add(y); },
            () => { queuePreviews.get(x.selection).at -= 300000; },
            () => { state.data.reports.build_room_sync_plan.revision = "b".repeat(64); }
          ]) {
            state.selectedActions.clear();
            add(x);
            assert.ok(preview(x));
            const pending = review();
            change();
            accept.click();
            await pending;
            checkClosed();
            assert.deepEqual(requests, []);
          }
        """)

    def test_expiry_while_dialog_is_open_cancels_and_requires_new_preview(self):
        self.check_queue(r"""
          const pending = review();
          queuePreviews.get(x.selection).at -= 300000;
          refreshQueueExpiry();
          assert.ok(!dialog.open);
          accept.click();
          await pending;
          checkClosed();
          assert.deepEqual(selected(), [x.selection]);
          assert.equal(validQueuePreview(x), null);
          input.value = "EXECUTE";
          await runQueuedActions(true);
          checkClosed();
          assert.deepEqual(requests, []);
        """)

    def test_unobserved_dry_run_discards_previous_ticket_and_never_sends_intent(self):
        self.check_queue(r"""
          input.value = "EXECUTE";
          await runQueuedActions(false);
          assert.deepEqual(requests, [{service:x.service, data:x.data, plan_key:x.planKey}]);
          assert.equal(validQueuePreview(x), null);
          assert.equal(state.lastQueueResult.results[0].ok, false);
          input.value = "EXECUTE";
          await runQueuedActions(true);
          checkClosed();
          assert.equal(requests.length, 1);
        """)

    def test_expiry_between_two_writes_blocks_the_second_request(self):
        self.check_queue(r"""
          add(y);
          assert.ok(preview(y));
          const receipt = {...report({rows:[{ok:true, status:"executed"}]}),
            file:"receipt.json", observation:{execute:true, matched:1}};
          loadData = async () => { state.data.reports[x.service] = receipt; };
          authFetch = async (_, options) => {
            requests.push(JSON.parse(options.body));
            queuePreviews.get(y.selection).at -= 300000;
            return {ok:true, text:async () => JSON.stringify({
              ok:true, report_file:receipt.file, report_revision:receipt.revision
            })};
          };
          const pending = review();
          accept.click();
          await pending;
          checkClosed();
          assert.deepEqual(requests.map(body => body.data), [x.data]);
          const [first, second] = state.lastQueueResult.results;
          assert.equal(first.ok, true);
          assert.equal(first.outcome, "executed");
          assert.equal(second.skipped, true);
          assert.equal(second.error, "plan_or_preview_invalid");
          assert.deepEqual(selected(), []);
          assert.equal(queuePreviews.size, 0);
        """)

    def test_unavailable_dialog_cannot_fall_back_to_execution(self):
        self.check_queue(r"""
          dialog.showModal = undefined;
          input.value = "EXECUTE";
          await assert.rejects(runQueuedActions(true), /browser/);
          checkClosed();
          assert.deepEqual(selected(), [x.selection]);
          assert.deepEqual(requests, []);
        """)

    def test_double_submit_and_unobserved_result_cannot_replay_a_write(self):
        self.check_queue(r"""
          const pending = review();
          await runQueuedActions(true);
          assert.ok(dialog.open);
          accept.click();
          accept.click();
          await pending;
          checkClosed();
          assert.deepEqual(requests, [{service:x.service, data:x.data, plan_key:x.planKey,
            preview_token:"ticket", execute:true, confirm_execute:"EXECUTE"}]);
          const result = state.lastQueueResult.results[0];
          assert.equal(result.ok, false);
          assert.equal(result.outcome, "unknown");
          assert.deepEqual(selected(), []);
          assert.equal(validQueuePreview(x), null);
          add(x);
          input.value = "EXECUTE";
          await runQueuedActions(true);
          checkClosed();
          assert.equal(requests.length, 1);
        """)
