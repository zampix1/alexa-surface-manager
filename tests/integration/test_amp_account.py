"""Account binding and fail-closed behavior without a cloud session."""

from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from test_c3_confirm_gating import _make, fa
from alexa_surface_manager import client as cloud
from alexa_surface_manager.panel_evidence import PanelRejected, capture_panel_report


def _entry(**changes):
    auth = dict(domain="amazon.it", serial="b" * 32, refresh_token="fixture", customer_id="test")
    return SimpleNamespace(entry_id="fixture", data={"amazon_auth": {**auth, **changes}}, disabled_by=None)


class AccountSelectionTest(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        hass, _, _, keep = _make()
        self.addCleanup(keep["_tmp"].cleanup)
        self.entry = _entry()
        self.client = cloud.AlexaCloudClient(hass, entry=self.entry)

    async def test_old_selector_never_opens_storage_or_implicit_session(self):
        with patch.object(Path, "read_text", side_effect=AssertionError), patch.object(
            cloud.AmazonSessions, "open"
        ) as login:
            for account in (None, "", "first@example.org", "other@example.org"):
                client = cloud.AlexaCloudClient(self.client.hass, account)
                with self.assertRaisesRegex(fa.HomeAssistantError, "reconfigure"):
                    await client._async_login()
            login.assert_not_called()

    async def test_malformed_and_disabled_entries_fail_before_login(self):
        disabled = _entry()
        disabled.disabled_by = "user"
        with patch.object(cloud.AmazonSessions, "open") as login:
            for entry in (disabled, _entry(domain="amazon.it.example.org"), _entry(serial=""),
                          _entry(refresh_token=""), SimpleNamespace(data=None)):
                client = cloud.AlexaCloudClient(self.client.hass, entry=entry)
                self.assertFalse(client.has_amazon_auth)
                with self.assertRaises(fa.HomeAssistantError) as error:
                    await client._async_login()
                self.assertNotIn("fixture", str(error.exception))
                self.assertNotIn("example.org", str(error.exception))
            login.assert_not_called()

    async def test_identity_survives_option_updates_but_expires_on_reload(self):
        identity = await self.client.async_account_identity()
        self.assertRegex(identity, r"^[a-f0-9]{64}$")
        self.entry.options = {"room_name_map": {"A": "B"}}
        self.assertEqual(identity, await self.client.async_account_identity())
        reloaded = cloud.AlexaCloudClient(self.client.hass, entry=self.entry)
        self.assertNotEqual(identity, await reloaded.async_account_identity())

    async def test_credential_replacement_disables_old_client_immediately(self):
        with patch.object(cloud.AmazonSessions, "open") as login:
            self.entry.data = _entry(refresh_token="replacement").data
            self.assertTrue(self.client.has_auth_changed)
            self.assertFalse(self.client.has_amazon_auth)
            with self.assertRaisesRegex(fa.HomeAssistantError, "reconfigure"):
                await self.client._async_login()
            login.assert_not_called()

    async def test_reloaded_account_cannot_use_an_old_preview(self):
        identity = await self.client.async_account_identity()
        with capture_panel_report("rename_endpoint", account=identity), patch.object(
            cloud.AmazonSessions, "open"
        ) as login:
            for new in (_entry(customer_id="other"), _entry(domain="amazon.com"), _entry(serial="b"*32)):
                client = cloud.AlexaCloudClient(self.client.hass, entry=new)
                with self.assertRaisesRegex(PanelRejected, "panel_account_changed"):
                    await client._async_login()
            login.assert_not_called()

    async def test_capture_requires_successful_report_write(self):
        with capture_panel_report("inventory") as evidence:
            with patch.object(Path, "write_text", side_effect=OSError):
                with self.assertRaises(OSError):
                    await self.client.async_write_report("inventory", {"status": "unwritten"}, "reports")
            self.assertFalse(evidence.file)
            self.assertIsNone(evidence.report)
            result = await self.client.async_write_report("inventory", {"status": "recorded"}, "reports")
            self.assertEqual(evidence.file, Path(result).name)
            self.assertEqual(evidence.report, {"status": "recorded"})
