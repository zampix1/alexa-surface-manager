"""Verify membership evidence in the single-page panel inventory."""

import shutil
import unittest

import test_panel_device_editor as editor
import test_panel_selection_21 as selection


@unittest.skipUnless(shutil.which("node"), "node not available")
class GroupReviewFocus(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        selection.QueueSelection.setUpClass()
        cls.bundle = selection.QueueSelection.bundle

    def test_completed_group_review_and_cancellation_focus_visible_feedback(self):
        selection.QueueSelection.check_js(self, r"""
          const group = field("group-rename-review"), status = field("queue-status");
          field("device-result").hidden = true;
          status.classList = {};
          for (const node of [group,status]) {
            node.getClientRects = () => node.textContent ? [1] : [];
            node.scrollIntoView = () => {};
          }
          renderDeviceEditor = () => {};
          const action = {...x, service:"rename_group",target:"West → East"};
          runReviewedQueue = async () => {
            state.lastQueueResult = {execute:true,results:[{action,ok:true}]};
          };
          renderActionQueue = () => renderRenameReview([]);
          await runQueuedActions(true);
          assert.match(group.textContent,/Rinomina verificata/);
          assert.ok(group.focused);
          group.focused = false;
          runReviewedQueue = async () => "cancelled";
          renderActionQueue = () => renderRenameReview([action]);
          await runQueuedActions(true);
          assert.ok(status.focused);
          assert.equal(group.focused,false);
          assert.match(status.textContent,/Nessuna modifica inviata/);
        """)


@unittest.skipUnless(shutil.which("node"), "node not available")
class MembershipReadback(unittest.TestCase):
    def check_inventory(self, scenario):
        editor.DeviceEditorPanel.run_panel(self, r"""
          const mask = n => "sha1:" + n.toString(16).padStart(12, "0");
          endpoint.endpoint_id_masked = mask(1);
          source.group_id_masked = mask(2);
          destination.group_id_masked = mask(3);
          const member = (room, id=endpoint.endpoint_id_masked) =>
            ({group_id_masked:room.group_id_masked, member_id_masked:id});
          let snapshot;
          function inventory(fromCount, toCount, members) {
            const groups = [{...source,member_count:fromCount}, {...destination,member_count:toCount}];
            snapshot = {...report({groups, endpoints:[endpoint], members}),
              groups_complete:true, endpoints_complete:true, max_panel_rows:250,
              counts:{groups:2, endpoints:1, members:members.length}};
          }
          const response = data => ({ok:true, text:async()=>JSON.stringify(data)});
          authFetch = async(path, options) => {
            if (path.endsWith("/panel-data")) return response({reports:{inventory:snapshot}});
            assert.deepEqual(JSON.parse(options.body), {service:"refresh_inventory",data:{}});
            return response({ok:true, report_file:snapshot.file, report_revision:snapshot.revision});
          };
        """ + scenario)

    def test_move_requires_consistent_members_per_room(self):
        self.check_inventory(r"""
          // A member outside the smart-home catalog can still belong to a room.
          inventory(1,1,[member(source,mask(4)),member(destination)]);
          assert.equal(await verifyDeviceChange(move),true);
          inventory(1,1,[member(destination)]);
          assert.equal(await verifyDeviceChange(move),false);
        """)

    def test_duplicate_rows_cannot_confirm_a_direct_edit(self):
        self.check_inventory(r"""
          const add = {operation:"add",endpoint,destination};
          inventory(0,1,[member(destination)]);
          assert.equal(await verifyDeviceChange(add),true);
          inventory(0,2,[member(destination),member(destination)]);
          assert.equal(await verifyDeviceChange(add),false);
        """)

    def test_source_removal_requires_consistent_destination_members(self):
        self.check_inventory(r"""
          const addition = {ok:true, endpointMask:endpoint.endpoint_id_masked,
            groupMask:destination.group_id_masked,groupName:destination.name};
          const removal = {deviceChange:move,data:{name:endpoint.name,group_name:source.name}};
          const canRemove = async()=> (await verifyQueuedTargetMembership(addition, removal)).ok;
          inventory(1,1,[member(source),member(destination)]);
          assert.equal(await canRemove(),true);
          inventory(1,2,[member(source),member(destination)]);
          assert.equal(await canRemove(),false);
          inventory(1,2,[member(source),member(destination),member(destination)]);
          assert.equal(await canRemove(),false);
        """)
