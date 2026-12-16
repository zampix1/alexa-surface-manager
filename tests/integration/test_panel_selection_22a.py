"""Proposal targets and current-session checks in the two panel editors."""

import unittest

import test_panel_rooms_21c as rooms


class EditorSelectionTests(unittest.TestCase):
    run_js = rooms.RoomPanelTests.run_js
    setup = rooms.RoomPanelTests.setup + """
        globalThis.Option = class extends Element {
          constructor(text,value) {super("option"); this.text=text; this.value=value;}
        };
        const get = key => document.getElementById(key);
        for (const key of ["group-rename-source","group-rename-name","group-rename-search",
          "device-endpoint","device-search","device-name","device-operation","device-room-search",
          "device-source","device-destination"]) {
          const el = get(key);
          el.parentElement = new Element("label");
          el.value = "";
          Object.defineProperty(el, "options", {get:()=>el.children});
          el.add = opt=>el.appendChild(opt);
          el.replaceChildren = (...opts)=>{el.children=opts;el.value=opts[0]?.value || "";};
        }
        get("device-editor").hidden=false;
        const groupSelect=get("group-rename-source"), groupName=get("group-rename-name");
    """

    @classmethod
    def setUpClass(cls):
        rooms.RoomPanelTests.setUpClass()
        cls.bundle = rooms.RoomPanelTests.bundle

    def test_changing_group_clears_the_previous_name_only_once(self):
        data = self.run_js(self.setup + """
          renderGroupRename();
          groupSelect.value=mask("a"); renderGroupRename();
          groupName.value="New name"; renderGroupRename();
          const first=groupName.value;
          groupSelect.value=mask("b"); renderGroupRename();
          const cleared=groupName.value;
          groupName.value="Other"; renderGroupRename();
          console.log(JSON.stringify([first,cleared,groupName.value]));
        """)
        self.assertEqual(data, ["New name", "", "Other"])

    def test_historical_inventory_allows_lookup_but_neither_proposal(self):
        data = self.run_js(self.setup + """
          const calls=[];
          runAction=async service=>{calls.push(service); return {};};
          state.data.setup.inventory_current=true;
          renderGroupRename();
          groupSelect.value=mask("b"); renderGroupRename();
          groupName.value="Other";
          renderDeviceEditor();
          get("device-endpoint").value=mask("s"); renderDeviceEditor();
          get("device-name").value="New name"; renderDeviceEditor();
          const enabled=!get("device-submit").disabled;
          state.data.setup.inventory_current=false;
          await prepareGroupRename({preventDefault(){}});
          const proposal=deviceProposal(deviceInventory());
          renderDeviceEditor(); renderGroupRename();
          const locked=[get("device-submit").disabled, get("device-operation").disabled,
            get("group-rename-submit").disabled,groupName.disabled];
          const readable=!get("device-endpoint").disabled && !!deviceInventory();
          const hints=[get("device-hint").textContent,get("group-rename-hint").textContent];
          state.data.setup.inventory_current=true;
          renderGroupRename(); renderDeviceEditor();
          console.log(JSON.stringify({enabled,calls,proposal,locked,readable,hints,
            restored:!groupSelect.disabled && !get("device-operation").disabled}));
        """)
        self.assertTrue(data["enabled"])
        self.assertEqual(data["calls"], [])
        self.assertIsNone(data["proposal"])
        self.assertTrue(all(data["locked"]))
        self.assertTrue(data["readable"])
        self.assertIn("Aggiorna elenco", data["hints"][0])
        self.assertIn("Aggiorna gruppi", data["hints"][1])
        self.assertTrue(data["restored"])

    def test_back_label_identifies_original_card_after_device_switch(self):
        data = self.run_js(self.setup + """
          state.editorOrigin={id:mask("l"),revision:report.revision};
          renderDeviceEditor();
          const labels=["l","s","l"].map(id=>{
            get("device-endpoint").value=mask(id); renderDeviceEditor();
            return get("editor-back").textContent;
          });
          console.log(JSON.stringify(labels));
        """)
        self.assertEqual(data, [
            "Torna alla scheda", "Torna alla scheda iniziale", "Torna alla scheda"
        ])
