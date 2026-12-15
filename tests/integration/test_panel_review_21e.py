"""Verify exactly what a user reviews before a queue can be submitted."""

import shutil
import unittest

import test_panel_selection_21 as selection


@unittest.skipUnless(shutil.which("node"), "node not available")
class QueueReview(unittest.TestCase):
    check_js = selection.QueueSelection.check_js

    @classmethod
    def setUpClass(cls):
        selection.QueueSelection.setUpClass()
        cls.bundle = selection.QueueSelection.bundle

    def test_exact_confirmation_is_necessary_but_not_sufficient(self):
        self.check_js("""
          const input = field("queue-confirm"), review = field("queue-execute");
          for (const word of ["", "execute", " EXECUTE", "EXECUTE ", "EXECUTE"]) {
            input.value = word;
            updateQueueConfirmation();
            assert.equal(review.disabled, word !== "EXECUTE");
          }
          input.disabled = true;
          updateQueueConfirmation();
          assert.ok(review.disabled);
          input.disabled = false;
          queueBusy = true;
          updateQueueConfirmation();
          assert.ok(review.disabled);
        """)

    def test_single_move_lists_both_steps_in_dispatch_order(self):
        self.check_js(r"""
          const change = {operation:"move", endpoint:{name:"Fixture",endpoint_id_masked:"e"},
            source:{name:"West",group_id_masked:"w"},destination:{name:"East",group_id_masked:"d"}};
          const step = (a, service, group_name)=>({...a, service, deviceChange:change,
            data:{name:"Fixture",entity_id:"light.fixture",group_name}});
          const remove = step(x,"remove_endpoint_from_group","West");
          const insert = step(y,"add_endpoint_to_group","East");
          assert.equal(queueIntent([remove,insert]),"move");
          assert.ok(!deviceActionsMatch([remove],change));
          assert.ok(!deviceActionsMatch([remove,{...insert,data:remove.data}],change));
          const pending = confirmQueueExecute([remove,insert]);
          assert.match(field("queue-execute-summary").textContent,/1 spostamento in 2 passaggi/);
          assert.equal(field("queue-execute-confirm").textContent,"Conferma spostamento");
          const labels = field("queue-execute-list").children.map(el=>el.textContent);
          assert.equal(labels.length,2);
          assert.match(labels[0],/Aggiungi.*Fixture.*East.*light\.fixture/);
          assert.match(labels[1],/Rimuovi.*Fixture.*West.*light\.fixture/);
          field("queue-execute-cancel").click();
          assert.equal(await pending,false);
        """)

    def test_excluded_actions_are_separate_and_reset_for_next_review(self):
        self.check_js("""
          const local = {...y,executeAllowed:false,service:"build_yaml_editor",target:"Fixture local"};
          const mixed = [x,local];
          renderQueueItems(mixed,false);
          const rows = field("queue-items").children[0].children;
          assert.equal(rows[1].children[0].textContent,"Solo anteprima");
          const excluded = field("queue-excluded");
          const pending = confirmQueueExecute(mixed);
          assert.match(field("queue-execute-summary").textContent,/1 azione da inviare, 1 esclusa/);
          assert.equal(field("queue-execute-list").children.length,1);
          assert.match(field("queue-execute-list").children[0].textContent,/Fixture 0.*New 0/);
          assert.equal(excluded.hidden,false);
          assert.match(excluded.children[1].children[0].textContent,/Fixture local/);
          field("queue-execute-cancel").click();
          assert.equal(await pending,false);
          const group = {...z,service:"rename_group",data:{group_name:"West",new_name:"East"}};
          const next = confirmQueueExecute([group]);
          assert.equal(excluded.hidden,true);
          assert.equal(excluded.children.length,0);
          assert.match(field("queue-execute-title").textContent,/gruppo/);
          assert.match(field("queue-execute-list").children[0].textContent,/West.*East/);
          assert.doesNotMatch(field("queue-execute-list").children[0].textContent,/fixture_2/);
          assert.equal(field("queue-execute-confirm").textContent,"Conferma rinomina");
          field("queue-execute-cancel").click();
          assert.equal(await next,false);
        """)
