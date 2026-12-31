"""Synthetic tests for independent Amazon sign-in and session isolation."""

import asyncio
import subprocess
import sys
import tempfile
from contextlib import asynccontextmanager
from http.cookies import SimpleCookie
from types import SimpleNamespace
import unittest
from urllib.parse import parse_qs, urlsplit
from unittest.mock import AsyncMock, Mock, patch

from asm_test_paths import TEST_DIR
from test_s4b3b_import_flow import cf
from alexa_surface_manager import amazon_auth as auth


def _device(**changes):
    return {"domain": "amazon.it", "serial": "a" * 32, "refresh_token": "fixture",
            "customer_id": "account-a", **changes}


class _Terminal(Exception):
    pass


class _Enrollment:
    def __init__(self, domain):
        self.domain = domain
        self.serial = "a" * 32
        self.oauth_url = (
            f"https://www.{domain}/ap/register?openid.return_to=https://www.{domain}/ap/maplanding"
            "&language=en_US&openid.oa2.code_challenge=synthetic&openid.oa2.scope=a+b"
        )

    def parse_redirect_url(self, url):
        if not url.endswith("?code=synthetic"):
            raise ValueError
        return "synthetic"

    async def async_register(self, session, code):
        if code != "synthetic":
            raise ValueError
        return SimpleNamespace(**_device(), mac_dms={"private": "do-not-store"})


class _Jar:
    def __init__(self):
        self.cookies = SimpleCookie()

    def update_cookies(self, values, origin):
        if origin != "https://alexa.amazon.it":
            raise ValueError("unexpected origin")
        for key, value in values.items():
            self.cookies[key] = value

    def filter_cookies(self, origin):
        return self.cookies


class _HTTP:
    def __init__(self):
        self.cookie_jar = _Jar()
        self.detach = Mock()
        self.requests = []

    @asynccontextmanager
    async def get(self, url, *, allow_redirects):
        self.requests.append((url, allow_redirects))
        yield SimpleNamespace(status=200)


class SharedLibraryTests(unittest.IsolatedAsyncioTestCase):
    def test_setup_and_config_flow_can_import_before_alexapy(self):
        # A top-level import here could cache the old module while Core
        # installs a different version for another integration.
        # Run the setup stubs in a fresh interpreter, independent of the
        # integrations and fake modules already cached by the test runner.
        result = subprocess.run(
            [sys.executable, "-B", "-c", """
import sys
sys.modules["alexapy"] = None
import test_s4b3b_import_flow
import alexa_surface_manager.diagnostics
assert sys.modules["alexapy"] is None
"""],
            cwd=TEST_DIR, capture_output=True, timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    async def test_first_use_delegates_to_core(self):
        hass = object()
        load = AsyncMock()
        helper = SimpleNamespace(async_import_module=load)
        with patch.dict(sys.modules, {"homeassistant.helpers.importlib": helper}):
            self.assertIs(await auth.async_library(hass), load.return_value)
        load.assert_awaited_once_with(hass, "alexapy")


class IndependentSignIn(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        library = SimpleNamespace(EnrollmentFlow=_Enrollment, EnrollmentError=ValueError,
                                  AuthTerminalError=_Terminal, TokenManager=Mock, DeviceCredentials=Mock)
        self.library = library
        self.real_import = auth.async_library
        self.loader = self.enterContext(patch.object(auth, "async_library", return_value=library))
        self.http = self.enterContext(patch.object(auth, "_new_session", side_effect=lambda _: _HTTP()))
        self.enterContext(patch.object(auth, "URL", str))
        self.flow = cf.AlexaSurfaceManagerConfigFlow()
        root = self.enterContext(tempfile.TemporaryDirectory())
        self.flow.hass = SimpleNamespace(
            config=SimpleNamespace(path=lambda: root),
            async_add_executor_job=asyncio.to_thread,
            config_entries=SimpleNamespace(
                async_get_entry=Mock(side_effect=lambda _: self.flow._target),
            ),
        )
        self.flow.async_abort = lambda **kwargs: kwargs
        self.flow.async_update_and_abort = Mock(return_value={"type": "abort"})
        self.redirect = {"redirect_url": "https://www.amazon.com/ap/maplanding?code=synthetic"}

    async def start(self):
        return await self.flow.async_step_user({"marketplace": "amazon_it"})

    async def test_local_setup_and_market_selection_defer_the_shared_import(self):
        await self.flow.async_step_user()
        self.loader.assert_not_awaited()
        result = await self.flow.async_step_user({"marketplace": "local"})
        self.assertNotIn("amazon_auth", result["data"])
        self.loader.assert_not_awaited()
        await self.start()
        self.loader.assert_awaited_once_with(self.flow.hass)

    async def test_link_does_not_persist_password_otp_redirect_or_device_keys(self):
        pending = await self.start()
        self.assertEqual(pending["step_id"], "amazon")
        self.assertEqual(pending["data_schema"].schema["redirect_url"].config["type"], "password")
        self.http.assert_not_called()
        result = await self.flow.async_step_amazon(self.redirect)
        self.assertEqual(result["data"], {"account": "", "amazon_auth": _device(), "fixed_policies": True})
        self.assertEqual(result["options"]["room_name_map"], {})
        self.assertIsNone(self.flow._attempt)

    async def test_italian_login_uses_amazon_com_with_localized_sdk_link(self):
        step = await self.start()
        display = step["description_placeholders"]
        url = urlsplit(display["login_url"])
        self.assertEqual(display["marketplace"], "amazon.it")
        self.assertEqual(display["login_host"], "www.amazon.com")
        self.assertEqual((url.scheme, url.netloc, url.path), ("https", "www.amazon.com", "/ap/register"))
        original = parse_qs(urlsplit(self.flow._attempt.oauth_url).query)
        self.assertEqual(parse_qs(url.query), dict(original, language=["it_IT"]))
        self.assertEqual(original["openid.return_to"], ["https://www.amazon.com/ap/maplanding"])

    async def test_other_market_keeps_its_original_link_and_redirect(self):
        step = await self.flow.async_step_user({"marketplace": "amazon_de"})
        display = step["description_placeholders"]
        self.assertEqual(display["login_url"], self.flow._attempt.oauth_url)
        self.assertEqual(display["login_host"], "www.amazon.de")
        pending = await self.flow.async_step_amazon(self.redirect)
        self.assertEqual(pending["errors"], {"base": "invalid_redirect"})
        self.http.assert_not_called()
        result = await self.flow.async_step_amazon({"redirect_url": "https://www.amazon.de/ap/maplanding?code=synthetic"})
        self.assertEqual(result["data"]["amazon_auth"]["domain"], "amazon.de")

    async def test_rejects_mismatched_sdk_callback_and_unexpected_market(self):
        flow = _Enrollment("amazon.com")
        flow.oauth_url += "&openid.return_to=https://example.invalid/"
        with self.assertRaises(ValueError):
            auth.login_url(flow, "amazon.it")
        with self.assertRaises(ValueError):
            auth.enrollment_domain("example.invalid")

    async def test_italian_device_token_and_cookie_destinations_are_distinct(self):
        library = self.library
        with patch.object(library, "DeviceCredentials", SimpleNamespace), patch.object(
            library, "TokenManager", side_effect=lambda device: device
        ):
            self.assertEqual(auth._manager(library, _device()).domain, "amazon.com")
            self.assertEqual(auth._manager(library, _device(), regional=True).domain, "amazon.it")
        transport = auth._AuthTransport(Mock(), "amazon.it")
        self.assertEqual(transport.endpoints, {
            "https://api.amazon.com/auth/register", "https://api.amazon.com/auth/token",
            "https://api.amazon.com/auth/deregister", "https://www.amazon.it/ap/exchangetoken/cookies",
        })

    async def test_invalid_urls_never_contact_amazon_or_reappear_in_forms(self):
        await self.start()
        for url in (
            "https://www.amazon.com.example.org/ap/maplanding?code=synthetic",
            "https://www.amazon.it/ap/maplanding?code=synthetic",
            "http://www.amazon.com/ap/maplanding?code=synthetic",
            "https://:@www.amazon.com/ap/maplanding?code=synthetic",
            "https://www.amazon.com/elsewhere?code=synthetic",
            "https://www.amazon.com/ap/register?openid.return_to=https://www.amazon.com/ap/maplanding?code=synthetic",
            "https://www.amazon.com/ap/maplanding?unknown",
        ):
            previous = self.flow._attempt
            result = await self.flow.async_step_amazon({"redirect_url": url})
            self.assertEqual(result["errors"], {"base": "invalid_redirect"})
            self.assertNotIn(url, repr(result))
            self.assertIsNot(self.flow._attempt, previous)
        self.http.assert_not_called()

    async def test_expired_link_gets_a_new_verifier_without_network(self):
        await self.start()
        previous = self.flow._attempt
        self.flow._expires = 0
        result = await self.flow.async_step_amazon(self.redirect)
        self.assertEqual(result["errors"]["base"], "expired_sign_in")
        self.assertIsNot(self.flow._attempt, previous)
        self.http.assert_not_called()

    async def test_provider_error_is_not_in_form_or_entry(self):
        await self.start()
        with patch.object(cf, "async_register", side_effect=RuntimeError("private response")):
            result = await self.flow.async_step_amazon(self.redirect)
        self.assertEqual(result["errors"], {"base": "cannot_connect"})
        self.assertNotIn("private response", repr(result))
        self.flow.async_update_and_abort.assert_not_called()

    async def test_provider_value_error_is_sanitized_and_renews_link(self):
        await self.start()
        previous = self.flow._attempt
        with patch.object(previous, "async_register", side_effect=ValueError("private response")):
            result = await self.flow.async_step_amazon(self.redirect)
        self.assertEqual(result["errors"], {"base": "cannot_connect"})
        self.assertNotIn("private response", repr(result))
        self.assertIsNot(self.flow._attempt, previous)
        self.flow.async_update_and_abort.assert_not_called()

    async def test_incomplete_registration_is_not_a_bad_redirect(self):
        await self.start()
        previous = self.flow._attempt
        partial = SimpleNamespace(customer_id="private identity", refresh_token="")
        with patch.object(previous, "async_register", return_value=partial):
            result = await self.flow.async_step_amazon(self.redirect)
        self.assertEqual(result["errors"], {"base": "cannot_connect"})
        self.assertNotIn("private identity", repr(result))
        self.assertIsNot(self.flow._attempt, previous)
        self.flow.async_update_and_abort.assert_not_called()

    async def test_legacy_reconfiguration_preserves_reports_room_map_and_entry_identity(self):
        saved = {"output_dir": "checks", "room_name_map": {"A": "B"}}
        entry = SimpleNamespace(entry_id="fixture", data={"account": "old"}, options={**saved, "account": "legacy"})
        self.flow._get_reconfigure_entry = lambda: entry
        await self.flow.async_step_reconfigure({"marketplace": "amazon_it"})
        await self.flow.async_step_amazon(self.redirect)
        self.flow.async_update_and_abort.assert_called_once_with(
            entry, data={"account": "", "amazon_auth": _device()}, options=saved,
        )

    async def test_missing_identity_does_not_create_an_unbound_entry(self):
        await self.start()
        partial = _device(customer_id=None)
        with patch.object(cf, "async_register", return_value=partial), patch.object(
            cf, "async_revoke", new_callable=AsyncMock
        ) as revoke:
            result = await self.flow.async_step_amazon(self.redirect)
        self.assertEqual(result["reason"], "missing_identity")
        revoke.assert_awaited_once_with(self.flow.hass, partial)
        self.flow.async_update_and_abort.assert_not_called()

    async def test_upgraded_default_folder_can_move_reports_without_a_second_review(self):
        for previous in ({}, {"output_dir": cf.DEFAULT_OUTPUT_DIR}, {"output_dir": ""}):
            entry = SimpleNamespace(data={"account": ""}, options=previous)
            flow = cf.AlexaSurfaceManagerOptionsFlow(entry)
            flow.hass = self.flow.hass
            flow.async_create_entry = lambda **kwargs: kwargs
            flow.async_show_form = lambda **kwargs: kwargs
            self.assertNotIn("fixed_policies", (await flow.async_step_init())["data_schema"].schema)
            moved = await flow.async_step_init({"advanced": {"output_dir": "new_reports"}})
            entry.options = moved["data"]
            self.assertIs(entry.options["fixed_policies"], True)
            self.assertNotIn("fixed_policies", (await flow.async_step_init())["data_schema"].schema)
            self.assertEqual(entry.options["output_dir"], "new_reports")

    async def test_policy_change_needs_separate_explicit_confirmation(self):
        entry = SimpleNamespace(data={"account": ""}, options={"output_dir": "checks"})
        flow = cf.AlexaSurfaceManagerOptionsFlow(entry)
        flow.hass = self.flow.hass
        flow.async_create_entry = lambda **kwargs: kwargs
        flow.async_show_form = lambda **kwargs: kwargs
        form = await flow.async_step_init()
        self.assertIn("fixed_policies", form["data_schema"].schema)
        for flag in (False, 1, "true", None):
            result = await flow.async_step_init({"output_dir": "", "fixed_policies": flag})
            self.assertEqual(result["errors"], {"fixed_policies": "policy_review_required"})
        unchanged = await flow.async_step_init({"room_name_map": '{"A":"B"}'})
        self.assertEqual(unchanged["data"], {"output_dir": "checks", "room_name_map": {"A": "B"}})
        confirmed = await flow.async_step_init({"fixed_policies": True})
        self.assertTrue(confirmed["data"]["fixed_policies"])
        entry.options = confirmed["data"]
        self.assertNotIn("fixed_policies", (await flow.async_step_init())["data_schema"].schema)
        updated = await flow.async_step_init({"output_dir": "other"})
        self.assertTrue(updated["data"]["fixed_policies"])
        self.assertEqual(updated["data"]["output_dir"], "other")

    async def test_older_library_cannot_silently_change_authentication(self):
        with patch.object(auth, "async_library", return_value=SimpleNamespace()):
            result = await self.start()
            with self.assertRaisesRegex(auth.HomeAssistantError, "version"):
                await auth.AmazonSessions().open(self.flow.hass, _device(), None)
        self.assertEqual(result["reason"], "incompatible_library")
        self.http.assert_not_called()

    async def test_failed_shared_import_uses_setup_guidance_without_network(self):
        helper = SimpleNamespace(async_import_module=AsyncMock(side_effect=ImportError("private path")))
        with patch.dict(sys.modules, {"homeassistant.helpers.importlib": helper}):
            self.loader.side_effect = self.real_import
            result = await self.start()
            self.assertEqual(result["reason"], "incompatible_library")
            self.assertNotIn("private path", repr(result))
            with self.assertRaisesRegex(auth.HomeAssistantError, "version"):
                await auth.AmazonSessions().open(self.flow.hass, _device(), None)
            self.assertFalse(await auth.async_revoke(self.flow.hass, _device()))
        self.http.assert_not_called()

    async def test_concurrent_reauth_does_not_overwrite_a_newer_authorization(self):
        entry = SimpleNamespace(entry_id="fixture", data={"amazon_auth": _device(refresh_token="previous")}, options={})
        self.flow._get_reauth_entry = lambda: entry
        await self.flow.async_step_reauth(entry.data)
        entry.data = {"amazon_auth": _device(refresh_token="newer")}
        with patch.object(cf, "async_revoke", new_callable=AsyncMock) as revoke:
            result = await self.flow.async_step_amazon(self.redirect)
        self.assertEqual(result["reason"], "stale_enrollment")
        self.flow.async_update_and_abort.assert_not_called()
        revoke.assert_awaited_once_with(self.flow.hass, _device())

    async def test_removed_or_replaced_entry_cannot_finish_enrollment(self):
        old = _device(refresh_token="previous")
        entry = SimpleNamespace(entry_id="fixture", data={auth.AUTH: old}, options={})
        self.flow._get_reconfigure_entry = lambda: entry
        for current in (None, SimpleNamespace(**vars(entry))):
            await self.flow.async_step_reconfigure({"marketplace": "amazon_it"})
            with patch.object(self.flow.hass.config_entries, "async_get_entry", return_value=current), patch.object(
                cf, "async_revoke", return_value=True
            ) as revoke:
                result = await self.flow.async_step_amazon(self.redirect)
            self.assertEqual(result["reason"], "stale_enrollment")
            self.flow.async_update_and_abort.assert_not_called()
            revoke.assert_awaited_once_with(self.flow.hass, _device())
            self.assertEqual(entry.data[auth.AUTH], old)

    async def test_racing_new_entry_cleans_up_only_uncommitted_registration(self):
        await self.start()
        with patch.object(self.flow, "_abort_if_unique_id_configured", side_effect=RuntimeError), patch.object(
            cf, "async_revoke", new_callable=AsyncMock
        ) as revoke:
            with self.assertRaises(RuntimeError):
                await self.flow.async_step_amazon(self.redirect)
        revoke.assert_awaited_once_with(self.flow.hass, _device())

    async def test_reauth_does_not_allow_account_swap(self):
        entry = SimpleNamespace(entry_id="fixture", data={"amazon_auth": _device(customer_id="other")}, options={})
        self.flow._get_reauth_entry = lambda: entry
        await self.flow.async_step_reauth(entry.data)
        with patch.object(cf, "async_revoke", new_callable=AsyncMock) as revoke:
            result = await self.flow.async_step_amazon(self.redirect)
        self.assertEqual(result["reason"], "wrong_account")
        self.flow.async_update_and_abort.assert_not_called()
        revoke.assert_awaited_once_with(self.flow.hass, _device())

    async def test_reauth_removes_only_the_displaced_enrollment(self):
        old = _device(refresh_token="previous", serial="b" * 32)
        entry = SimpleNamespace(entry_id="fixture", data={"amazon_auth": old}, options={})
        self.flow._get_reauth_entry = lambda: entry
        await self.flow.async_step_reauth(entry.data)
        with patch.object(cf, "async_revoke", new_callable=AsyncMock) as revoke:
            await self.flow.async_step_amazon(self.redirect)
        self.flow.async_update_and_abort.assert_called_once()
        revoke.assert_awaited_once_with(self.flow.hass, old)

    async def test_failed_cleanup_warns_without_undoing_a_successful_reconfiguration(self):
        old = _device(refresh_token="private-former", serial="b" * 32)
        entry = SimpleNamespace(entry_id="fixture", data={"amazon_auth": old}, options={})
        self.flow._get_reconfigure_entry = lambda: entry
        await self.flow.async_step_reconfigure({"marketplace": "amazon_it"})
        with patch.object(cf, "async_revoke", return_value=False) as revoke:
            with self.assertLogs(cf.__name__, level="WARNING") as logs:
                result = await self.flow.async_step_amazon(self.redirect)
        self.assertEqual(result["type"], "abort")
        self.flow.async_update_and_abort.assert_called_once()
        revoke.assert_awaited_once_with(self.flow.hass, old)
        self.assertEqual(len(logs.records), 1)
        self.assertIn("Amazon", logs.output[0])
        for private in ("private-former", "fixture", "account-a", old["serial"]):
            self.assertNotIn(private, logs.output[0])

    async def test_failed_cleanup_of_wrong_account_warns_and_preserves_original(self):
        original = _device(customer_id="other")
        entry = SimpleNamespace(entry_id="fixture", data={"amazon_auth": original}, options={})
        self.flow._get_reauth_entry = lambda: entry
        await self.flow.async_step_reauth(entry.data)
        with patch.object(cf, "async_revoke", return_value=False) as revoke:
            with self.assertLogs(cf.__name__, level="WARNING") as logs:
                result = await self.flow.async_step_amazon(self.redirect)
        self.assertEqual(result["reason"], "wrong_account")
        self.flow.async_update_and_abort.assert_not_called()
        revoke.assert_awaited_once_with(self.flow.hass, _device())
        self.assertNotIn("fixture", logs.output[0])
        self.assertNotIn("account-a", logs.output[0])

    async def test_auth_posts_never_follow_redirects_or_use_an_unapproved_host(self):
        http = Mock()
        transport = auth._AuthTransport(http, "amazon.it")
        with self.assertRaises(ValueError):
            transport.post("https://example.org/auth/token")
        http.post.assert_not_called()
        with self.assertRaises(ValueError):
            transport.post("https://api.amazon.it/auth/token")
        transport.post("https://api.amazon.com/auth/token")
        http.post.assert_called_once_with("https://api.amazon.com/auth/token", allow_redirects=False)

    async def test_missing_cookies_missing_csrf_and_wrong_domain_fail_closed(self):
        for cookies in ({}, {".amazon.com": {"session": "x", "csrf": "y"}},
                        {".amazon.it": {"session": "x"}}, {".amazon.it": {"csrf": "y"}}):
            manager = AsyncMock()
            manager.async_exchange_cookies.return_value = cookies
            with patch.object(auth, "_manager", return_value=manager):
                with self.assertRaisesRegex(auth.HomeAssistantError, "temporarily unavailable"):
                    await auth.AmazonSessions().open(self.flow.hass, _device(), None)

    async def test_concurrent_clients_keep_separate_sessions_and_refresh_independently(self):
        left, right = auth.AmazonSessions(), auth.AmazonSessions()
        managers = {key: AsyncMock() for key in ("first", "second")}
        for key, manager in managers.items():
            manager.async_exchange_cookies.return_value = {
                ".amazon.it": {"session": key, "csrf": "csrf-" + key},
            }

        def manager_for(library, data, *, regional=False):
            return managers[data["refresh_token"]]

        async def open_and_close(client, key):
            session = await client.open(self.flow.hass, _device(refresh_token=key), None)
            try:
                cookies = session.http.cookie_jar.cookies
                self.assertEqual(cookies["session"].value, key)
                self.assertEqual(cookies["csrf"].value, "csrf-" + key)
            finally:
                await session.close()

        with patch.object(auth, "_manager", side_effect=manager_for):
            await asyncio.gather(open_and_close(left, "first"), open_and_close(right, "second"))
            left.clear()
            await asyncio.gather(open_and_close(left, "first"), open_and_close(right, "second"))
        for key, count in (("first", 2), ("second", 1)):
            self.assertEqual(managers[key].async_refresh_access_token.await_count, count)
            self.assertEqual(managers[key].async_exchange_cookies.await_count, count)

    async def test_cached_session_is_volatile_and_scoped_to_one_domain(self):
        manager = AsyncMock()
        manager.async_exchange_cookies.return_value = {
            ".amazon.it": {"session": "test", "csrf": "test"},
            ".amazon.com": {"other": "private"},
        }
        sessions = auth.AmazonSessions()
        with patch.object(auth, "_manager", return_value=manager):
            for _ in range(2):
                session = await sessions.open(self.flow.hass, _device(), None)
                self.assertEqual(set(session.http.cookie_jar.cookies), {"session", "csrf"})
                await session.close()
                session.http.detach.assert_called_once()
            self.assertEqual(manager.async_exchange_cookies.await_count, 1)
            sessions.clear()
            await (await sessions.open(self.flow.hass, _device(), None)).close()
            self.assertEqual(manager.async_exchange_cookies.await_count, 2)

    async def test_reauth_only_for_terminal_token_error_and_sanitized_message(self):
        for error in (_Terminal("secret"), RuntimeError("secret")):
            entry = SimpleNamespace(data={auth.AUTH: _device()}, async_start_reauth=Mock())
            manager = AsyncMock()
            manager.async_refresh_access_token.side_effect = error
            with patch.object(auth, "_manager", return_value=manager):
                with self.assertRaises(auth.HomeAssistantError) as caught:
                    await auth.AmazonSessions().open(self.flow.hass, _device(), entry)
            self.assertNotIn("secret", str(caught.exception))
            self.assertEqual(entry.async_start_reauth.called, isinstance(error, _Terminal))

    async def test_retired_registration_cannot_refresh_cache_or_trigger_reauth(self):
        for terminal in (False, True):
            with self.subTest(terminal=terminal):
                active = True
                entry = SimpleNamespace(data={auth.AUTH: _device()}, async_start_reauth=Mock())
                sessions = auth.AmazonSessions(active=lambda: active)
                manager = AsyncMock()

                async def revoke_during_refresh(transport):
                    nonlocal active
                    active = False
                    if terminal:
                        raise _Terminal("private response")

                manager.async_refresh_access_token.side_effect = revoke_during_refresh
                http = [_HTTP(), _HTTP()]
                self.http.side_effect = http
                with patch.object(auth, "_manager", return_value=manager):
                    with self.assertRaisesRegex(auth.HomeAssistantError, "reconfigure"):
                        await sessions.open(self.flow.hass, _device(), entry)
                manager.async_exchange_cookies.assert_not_awaited()
                entry.async_start_reauth.assert_not_called()
                self.assertEqual(sessions._cookies, {})
                for session in http:
                    session.detach.assert_called_once()

    async def test_entry_change_blocks_next_action_in_existing_session(self):
        from alexa_surface_manager.client import AlexaCloudClient

        for action in ("disable", "replace"):
            with self.subTest(action=action):
                entry = SimpleNamespace(entry_id="fixture", data={auth.AUTH: _device()}, disabled_by=None)
                client = AlexaCloudClient(self.flow.hass, entry=entry)
                manager = AsyncMock()
                manager.async_exchange_cookies.return_value = {
                    ".amazon.it": {"session": "synthetic", "csrf": "test"},
                }
                with patch.object(auth, "_manager", return_value=manager):
                    session = await client._async_login()
                self.assertTrue(client._sessions._cookies)
                if action == "disable":
                    entry.disabled_by = "user"
                else:
                    entry.data = {auth.AUTH: _device(refresh_token="changed")}
                session.http.request = Mock()
                with self.assertRaisesRegex(auth.HomeAssistantError, "reconfigure"):
                    await session.request("post", "/nexus/v1/graphql", {})
                session.http.request.assert_not_called()
                self.assertEqual(client._sessions._cookies, {})
                await session.close()

    async def test_cancellation_detaches_both_sessions(self):
        manager = AsyncMock()
        manager.async_refresh_access_token.side_effect = asyncio.CancelledError
        sessions = [_HTTP(), _HTTP()]
        self.http.side_effect = sessions
        with patch.object(auth, "_manager", return_value=manager):
            with self.assertRaises(asyncio.CancelledError):
                await auth.AmazonSessions().open(self.flow.hass, _device(), None)
        for http in sessions:
            http.detach.assert_called_once()

    async def test_revoke_requires_remote_acceptance_and_closes_transport(self):
        manager = AsyncMock()
        manager.async_deregister.return_value = False
        with patch.object(auth, "_manager", return_value=manager):
            self.assertFalse(await auth.async_revoke(self.flow.hass, _device()))
        manager.async_refresh_access_token.assert_awaited_once()
        transport = manager.async_refresh_access_token.await_args.args[0]
        manager.async_deregister.assert_awaited_once_with(transport)
        transport.http.detach.assert_called_once()

    async def test_revoke_stops_on_failed_refresh_and_closes_transport(self):
        manager = AsyncMock()
        manager.async_refresh_access_token.side_effect = _Terminal("private message")
        with patch.object(auth, "_manager", return_value=manager):
            self.assertFalse(await auth.async_revoke(self.flow.hass, _device()))
        manager.async_deregister.assert_not_awaited()
        manager.async_refresh_access_token.await_args.args[0].http.detach.assert_called_once()

    async def test_revoke_rejects_malformed_domains_and_is_best_effort(self):
        self.assertTrue(await auth.async_revoke(self.flow.hass, None))
        self.assertFalse(await auth.async_revoke(self.flow.hass, _device(domain="example.org")))
        self.http.assert_not_called()
        manager = AsyncMock()
        manager.async_deregister.return_value = True
        with patch.object(auth, "_manager", return_value=manager):
            self.assertTrue(await auth.async_revoke(self.flow.hass, _device()))
            manager.async_deregister.assert_awaited_once()
            manager.async_refresh_access_token.side_effect = RuntimeError("secret")
            self.assertFalse(await auth.async_revoke(self.flow.hass, _device()))
