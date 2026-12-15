"""Verify room explanations without contacting Alexa or Home Assistant."""

import unittest

import test_panel_rooms_21c as rooms


class RoomHelpTests(unittest.TestCase):
    run_js = rooms.RoomPanelTests.run_js
    setup = rooms.RoomPanelTests.setup

    @classmethod
    def setUpClass(cls):
        rooms.RoomPanelTests.setUpClass()
        cls.bundle = rooms.RoomPanelTests.bundle

    def test_device_type_and_voice_members_agree_across_views(self):
        result = self.run_js(self.setup + """
            const shade = data.endpoints[2];
            shade.ha = {domain:"cover",device_class:"shutter",status:"found"};
            const speaker = {name:"Echo Study",endpoint_id_masked:mask("e"),
              display_categories:["ALEXA_VOICE_ENABLED"]};
            data.endpoints.push(speaker);
            data.members.push(member("b","e"));
            data.groups[1].member_count++;
            report.counts.members++;
            report.counts.endpoints++;
            renderRoomStudio();
            const inv = deviceInventory();
            state.homeDevice={id:shade.endpoint_id_masked,revision:inv.revision,roomOrigin:true};
            const detail = homeDetails(shade,inv,new Map());
            const card = () => flatten(document.getElementById("device-card")).map(e=>e.textContent).join(" ");
            renderDeviceCard(detail,inv);
            const before=card();
            renderDeviceCard(detail,null);
            console.log(JSON.stringify([text(),before,card(),homeAssistantType(shade.ha)]));
        """)
        for view in result[:2]:
            self.assertIn("Echo Study", view)
        self.assertIn("Torna alla stanza", result[2])
        self.assertNotIn("Torna ai risultati", result[2])
        self.assertEqual(result[3], "Tapparella")

    def test_explain_exclusions_and_clear_simulation_when_inventory_changes(self):
        result = self.run_js(self.setup + """
            renderRoomStudio();
            id("studio-simulate").events.click();
            const lights = text();
            id("studio-command").value = "color_temperature";
            id("studio-command").events.change();
            id("studio-simulate").events.click();
            const white = text();
            renderRoomStudio();
            const same = text();
            report.revision = "next";
            renderRoomStudio();
            console.log(JSON.stringify([lights,white,same,text()]));
        """)
        self.assertIn("non risulta una luce", result[0])
        self.assertIn("regolazione del bianco", result[1])
        self.assertIn("Possibili destinatari · 0", result[2])
        self.assertNotIn("Possibili destinatari", result[3])
