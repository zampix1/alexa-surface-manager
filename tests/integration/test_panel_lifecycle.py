"""Verify that retained HTTP routes never outlive the active ASM client."""
from __future__ import annotations

import importlib
import shutil
import subprocess
from types import SimpleNamespace
import unittest
from unittest.mock import AsyncMock, Mock, patch

from test_c3_confirm_gating import fa


panel = importlib.import_module("alexa_surface_manager.panel")
components = importlib.import_module("homeassistant.components")


class NotFound(Exception):
    pass


class Conflict(Exception):
    def __init__(self, *, reason):
        super().__init__(reason)


class Request(dict):
    def __init__(self, hass):
        super().__init__(hass_user=SimpleNamespace(is_admin=True, is_active=True, id="reviewer"))
        self.app = {"hass": hass}
        self.json = AsyncMock(return_value={"service": "diff_inventory"})


class PanelLifecycleTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.hass = SimpleNamespace(
            data={}, http=Mock(), config=SimpleNamespace(path=lambda: "."),
            services=SimpleNamespace(async_call=AsyncMock()), async_add_executor_job=AsyncMock(),
        )
        self.frontend = Mock()
        self.register = AsyncMock()
        self.enterContext(patch.object(components, "panel_custom", SimpleNamespace(
            async_register_panel=self.register), create=True))
        self.enterContext(patch.object(components, "frontend", self.frontend, create=True))
        self.enterContext(patch.object(panel.web, "HTTPNotFound", NotFound, create=True))
        self.enterContext(patch.object(panel.web, "HTTPConflict", Conflict, create=True))
        self.request = Request(self.hass)
        await self.activate()

    async def activate(self):
        self.hass.data[fa.DOMAIN] = {panel.DATA_CLIENT: object()}
        await fa._async_register_panel(self.hass)

    async def test_sidebar_rebinds_without_reinstalling_static_routes(self):
        await fa._async_register_panel(self.hass)
        self.assertEqual(self.hass.http.register_view.call_count, 5)
        self.register.assert_awaited_once()
        kwargs = self.register.await_args.kwargs
        self.assertTrue(kwargs["require_admin"])
        self.assertEqual(kwargs["webcomponent_name"], "alexa-surface-manager-panel")
        self.assertEqual(kwargs["module_url"], panel.AlexaSurfaceManagerPanelModuleView.url)
        panel.async_unregister_panel(self.hass)
        panel.async_unregister_panel(self.hass)
        self.frontend.async_remove_panel.assert_called_once_with(self.hass, "alexa-surface-manager")
        self.hass.data.pop(fa.DOMAIN)
        await self.activate()
        self.assertEqual(self.hass.http.register_view.call_count, 5)
        self.assertEqual(self.register.await_count, 2)

    async def test_unloaded_routes_do_not_serve_cached_data_or_parse_actions(self):
        panel.async_unregister_panel(self.hass)
        for remove_state in (False, True):
            if remove_state:
                self.hass.data.pop(fa.DOMAIN)
            for call in self.hass.http.register_view.call_args_list:
                view = call.args[0]
                method = view.post if isinstance(view, panel.AlexaSurfaceManagerPanelActionView) else view.get
                with self.subTest(view=view.name, removed=remove_state), self.assertRaises(NotFound):
                    await method(self.request)
        self.request.json.assert_not_awaited()
        self.hass.async_add_executor_job.assert_not_awaited()
        self.hass.services.async_call.assert_not_awaited()
        self.assertNotIn(fa.DOMAIN, self.hass.data)

    async def test_reload_during_request_invalidates_old_report_and_action(self):
        async def reload_during_io(*args):
            panel.async_unregister_panel(self.hass)
            await self.activate()
            return {"service": "diff_inventory"}

        self.hass.async_add_executor_job.side_effect = reload_during_io
        self.request.json.side_effect = reload_during_io
        with self.assertRaises(Conflict):
            await panel.AlexaSurfaceManagerPanelDataView().get(self.request)
        with self.assertRaises(Conflict):
            await panel.AlexaSurfaceManagerPanelActionView().post(self.request)
        self.hass.services.async_call.assert_not_awaited()

    async def test_reinstalled_view_serves_only_current_state(self):
        view = panel.AlexaSurfaceManagerSummaryView()
        view.json = lambda value: value
        key = panel.DATA_DIAGNOSTICS_COORDINATOR
        self.hass.data[fa.DOMAIN][key] = SimpleNamespace(data={"old": True})
        panel.async_unregister_panel(self.hass)
        await self.activate()
        self.hass.data[fa.DOMAIN][key] = SimpleNamespace(data={"new": True})
        self.assertEqual(await view.get(self.request), {"new": True})


class PanelSessionTests(unittest.TestCase):
    def test_shell_does_not_read_ha_credentials(self):
        for text in (panel.PANEL_HTML, panel.PANEL_MODULE):
            for key in ("hassTokens", "access_token", "Bearer "):
                self.assertNotIn(key, text)
        self.assertIn("frame.asmFetch", panel.PANEL_HTML)

    @unittest.skipUnless(shutil.which("node"), "Node.js required for panel checks")
    def test_sidebar_tracks_session_and_limits_both_allowed_routes(self):
        bootstrap = """
        const assert = require("node:assert/strict");
        const location = new URL("https://example.invalid/");
        const customElements = new Map();
        customElements.define = customElements.set;
        const document = {createElement() {return {append() {}}}};
        class HTMLElement {
          attachShadow() {
            return this.shadowRoot = {
              append(...nodes) {this.frame = nodes.at(-1)},
              replaceChildren() {this.frame = null}
            };
          }
        }
        """
        checks = """
        const app = new (customElements.get("alexa-surface-manager-panel"))();
        const calls = [];
        const session = (id, version) => ({
          user: {id}, fetchWithAuth(path, options) {calls.push([version, path, options])}
        });
        app.hass = session("first", 1);
        app.isConnected = true;
        app.connectedCallback();
        const data = "/api/alexa_surface_manager/panel-data";
        const action = "/api/alexa_surface_manager/action";
        const frame = app.shadowRoot.frame;
        assert.equal(frame.src, "/api/alexa_surface_manager/panel");
        const dataset = {};
        frame.contentDocument = {documentElement: {dataset}};
        app.hass = {...session("first", 1), themes:{darkMode:true}};
        frame.onload();
        assert.deepEqual(dataset, {sidebar:"true",theme:"dark"});
        app.hass = {...session("first", 1), themes:{darkMode:false}};
        assert.equal(dataset.theme, "light");
        assert.equal(app.shadowRoot.frame, frame);
        const signal = new AbortController().signal;
        frame.asmFetch(data + "?inventory_page=2", {signal, headers: {extra: "no"}});
        app.hass = session("first", 2);
        assert.deepEqual(dataset, {sidebar:"true"});
        frame.asmFetch(action, {method: "POST", body: "{}", redirect: "follow"});
        assert.deepEqual(calls, [
          [1, data + "?inventory_page=2", {method:"GET", signal, redirect:"error"}],
          [2, action, {method:"POST", signal: undefined, redirect:"error",
                       body:"{}", headers:{"Content-Type":"application/json"}}]
        ]);
        for (const [path, method] of [
          [action, "GET"], [data, "POST"], [action + "?x=1", "POST"],
          ["https://other.invalid" + data, "GET"], [data + "#x", "GET"],
          ["/api/states", "GET"], [action, "PUT"]
        ]) assert.throws(() => frame.asmFetch(path, {method}));
        app.hass = session("second", 3);
        assert.throws(() => frame.asmFetch(data));
        const active = app.shadowRoot.frame;
        assert.notEqual(active, frame);
        app.hass = {...session("second", 3), themes:{darkMode:true}};
        frame.onload();
        assert.deepEqual(dataset, {sidebar:"true"});
        active.asmFetch(data);
        assert.equal(calls.at(-1)[0], 3);
        app.isConnected = false;
        app.disconnectedCallback();
        assert.throws(() => active.asmFetch(data));
        assert.equal(calls.length, 3);
        """
        result = subprocess.run(
            ["node"], input=bootstrap + panel.PANEL_MODULE + checks, encoding="utf-8",
            capture_output=True, timeout=15, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
