"""Exercise file-backed ASM services with a real executor and synthetic reports."""

from __future__ import annotations

import asyncio
from contextlib import ExitStack, contextmanager
import json
import os
from pathlib import Path
import threading
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from test_c3_confirm_gating import FakeCall, HAError, _handlers, _make, fa


class ReportExecutorTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        hass, client, root, keep = _make()
        self.addCleanup(keep["_tmp"].cleanup)
        # Other handler suites intentionally execute jobs inline. Here the
        # distinction between HA's thread and worker threads is the contract.
        hass.async_add_executor_job = asyncio.to_thread
        hass.states = SimpleNamespace(get=lambda _: None, async_all=lambda: [])
        client.inventory.update(generated_at="2026-01-01", counts={})
        self.hass = hass
        self.state = hass.data[fa.DOMAIN]
        self.handlers = _handlers(hass)
        self.root = Path(root)
        self.folder = self.root / fa.DEFAULT_OUTPUT_DIR
        self.folder.mkdir()
        (self.root / "alexa.yaml").write_text("{}", encoding="utf-8")
        self.inventory = client.inventory

    def write(self, name, data, stamp=100):
        path = self.folder / f"{name}.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        os.utime(path, (stamp, stamp))
        return path

    @contextmanager
    def check_executor(self):
        """Detect disk access, including calls hidden inside sync helpers."""
        loop_thread = threading.get_ident()
        calls = []

        def observe(method):
            original = getattr(Path, method)

            def wrapper(path, *args, **kwargs):
                if path == self.root or self.root in path.parents:
                    calls.append((method, threading.get_ident()))
                return original(path, *args, **kwargs)

            return patch.object(Path, method, wrapper)

        with ExitStack() as stack:
            for name in ("resolve", "glob", "stat", "lstat", "open", "unlink"):
                stack.enter_context(observe(name))
            yield
        self.assertTrue(calls, "The service did not reach the file-backed code")
        self.assertEqual([op for op, thread in calls if thread == loop_thread], [])

    async def test_panel_and_coordinator_run_report_scans_on_workers(self):
        from alexa_surface_manager import panel
        from test_s4b1a_config_entry_unload import diag

        for index in range(12):
            self.write(f"build_attention_report_20260101_0000{index:02d}",
                       {"status": "warning", "counts": {"warnings": index}}, stamp=100 + index)
        with self.check_executor():
            summary = await diag._async_load_diagnostic_summary(self.hass)
        self.assertEqual(summary["attention_counts"]["warnings"], 11)
        with self.check_executor():
            data = await panel._async_report_job(self.hass, panel._load_panel_data, summary)
        report = data["reports"]["build_attention_report"]
        self.assertEqual(report["counts"]["warnings"], 11)
        self.assertEqual(len(report["history"]), 8)

    async def test_public_output_is_never_scanned_by_panel_or_coordinator(self):
        from alexa_surface_manager import panel
        from test_s4b1a_config_entry_unload import diag

        folder = self.root / "www" / "reports"
        folder.mkdir(parents=True)
        self.state[fa.CONF_OUTPUT_DIR] = str(folder)
        with patch.object(Path, "glob", side_effect=AssertionError("Public folder scanned")):
            summary = await diag._async_load_diagnostic_summary(self.hass)
            self.assertIsNone(summary["output_dir"])
            with self.assertRaises(fa.ServiceValidationError):
                await panel._async_report_job(self.hass, panel._load_panel_data, summary)

    async def test_registered_readers_offload_lookup_and_io(self):
        self.write("start_discovery_1", {"status": "EXECUTED", "ok": True, "execute": True})
        self.write("diff_inventory_1", {"counts": {}}, stamp=101)
        self.write("inventory_1", self.inventory)
        self.write("inventory_2", self.inventory, stamp=101)
        self.write("build_homeless_triage_1", {"suggested_ignore_entries": []})
        self.write("build_repair_plan_1", {"findings": {}})
        self.write("apply_repair_plan_1", {"results": []})
        self.write("build_autofix_plan_1", {"safe_actions": []})
        self.write("suggest_ha_areas_from_alexa_1", {"rows": []})
        self.write("build_semantic_device_model_1", {"rows": []})
        self.write("audit_alexa_yaml_1", {"rows": []})
        self.write("build_native_discovery_preview_1", {"rows": []})

        for service in (
            "diff_inventory", "build_post_discovery_drift", "validate_policy", "render_policy",
            "build_policy_editor", "audit_alexa_to_ha", "build_room_sync_plan",
            "build_room_assignment_editor", "build_homeless_triage", "audit_alexa_yaml",
            "build_alexa_yaml_plan", "build_yaml_editor", "build_semantic_yaml_plan",
            "render_alexa_yaml", "build_native_discovery_preview", "build_native_readiness_report",
            "build_native_directive_plan", "build_native_state_report_preview", "validate_semantic_policy",
            "build_semantic_device_model", "build_master_feature_wizard", "render_semantic_policy",
            "build_autofix_plan", "apply_repair_plan", "rollback_apply_report", "apply_autofix_plan",
            "apply_ha_area_suggestions", "build_voice_ready_report", "build_attention_report",
            "export_report", "prune_reports",
        ):
            with self.subTest(service=service), self.check_executor():
                data = {"report_prefix": "inventory"} if service == "export_report" else {}
                await self.handlers[service](FakeCall(data))
        self.assertEqual(self.state["last_post_discovery_drift"]["status"], "ok")
        self.assertEqual(Path(self.state["last_inventory_diff"]["after_path"]).name, "inventory_2.json")

    async def test_missing_report_paths_also_run_in_workers(self):
        for service in (
            "apply_policy", "apply_semantic_policy", "apply_alexa_yaml_plan",
            "build_native_handler_fixtures", "build_native_dispatch_dry_run",
            "build_yaml_cleanup_plan", "build_approved_yaml_plan",
        ):
            with self.subTest(service=service), self.check_executor(), self.assertRaises(HAError):
                await self.handlers[service](FakeCall({}))

    async def test_explicit_report_path_checks_and_optional_triage(self):
        before = self.write("before", self.inventory)
        after = self.write("after", self.inventory)
        with self.check_executor():
            await self.handlers["diff_inventory"](FakeCall({"before_path": str(before), "after_path": str(after)}))
        self.assertEqual(Path(self.state["last_inventory_diff"]["before_path"]), before.resolve())
        with self.check_executor(), self.assertRaises(HAError):
            await self.handlers["apply_repair_plan"](FakeCall({"plan_path": "../unrelated.json"}))
        invalid = self.write("triage", [])
        for service in ("build_policy_editor", "render_policy"):
            with self.subTest(service=service), self.check_executor():
                await self.handlers[service](FakeCall({"triage_report_path": str(invalid)}))
                warning = self.state[f"last_{service.removeprefix('build_')}"]["warnings"][0]
                self.assertEqual(warning["status"], "triage_report_read_error")

    async def test_export_rejects_globs_and_non_files(self):
        for prefix in ("*", "../inventory", "subfolder/inventory", "inventory[0-9]"):
            with self.subTest(prefix=prefix), self.assertRaises(HAError):
                await self.handlers["export_report"](FakeCall({"report_prefix": prefix}))
        (self.folder / "inventory_1.json").mkdir()
        with self.assertRaises(HAError):
            await self.handlers["export_report"](FakeCall({"report_prefix": "inventory"}))

    async def test_pruning_only_considers_generated_asm_names(self):
        first = self.write("inventory_20260101_000000", {})
        latest = self.write("inventory_20260101_000000_2", {}, stamp=101)
        other = self.write("unrelated_20260101_000000", {})
        manual = self.write("inventory", {})
        with self.check_executor():
            await self.handlers["prune_reports"](FakeCall({
                "execute": True, "confirm": True, "keep_days": 0, "keep_latest": 1,
            }))
        self.assertFalse(first.exists())
        self.assertTrue(all(path.exists() for path in (latest, other, manual)))
        self.assertEqual(self.state["last_prune_reports"]["counts"]["deleted"], 1)

    async def test_pruning_outside_asm_is_preview_only(self):
        options = {"keep_days": 0, "keep_latest": 1}
        for directory in (".", "other_integration", f"{fa.DEFAULT_OUTPUT_DIR}_copy"):
            with self.subTest(directory=directory):
                self.folder = self.root / directory
                self.folder.mkdir(exist_ok=True)
                first = self.write("inventory_20260101_000000", {"foreign": True})
                latest = self.write("inventory_20260101_000001", {}, stamp=101)
                with self.check_executor():
                    await self.handlers["prune_reports"](FakeCall({**options, "output_dir": directory}))
                preview = self.state["last_prune_reports"]
                self.assertTrue(preview["preview_only"])
                self.assertEqual(preview["counts"]["candidates"], 1)
                self.assertEqual(preview["counts"]["deleted"], 0)
                self.assertEqual(preview["status"], "dry_run")
                self.state[fa.CONF_OUTPUT_DIR] = directory
                for override in ({}, {"output_dir": str(self.folder)}):
                    with patch.object(Path, "glob", side_effect=AssertionError("Scanned foreign directory")):
                        with self.check_executor(), self.assertRaises(fa.ServiceValidationError):
                            await self.handlers["prune_reports"](FakeCall({
                                **options, **override, "execute": True, "confirm": True,
                            }))
                self.assertTrue(first.exists() and latest.exists())

    async def test_pruning_asm_subfolder_preserves_confirmation_gate(self):
        self.folder = self.folder / "daily"
        self.folder.mkdir()
        first = self.write("inventory_20260101_000000", {})
        latest = self.write("inventory_20260101_000001", {}, stamp=101)
        options = {"output_dir": str(self.folder), "keep_days": 0, "keep_latest": 1}
        for request, status in (
            ({"confirm": True}, "dry_run"), ({"execute": True}, "blocked"),
            ({"execute": True, "confirm": True}, "executed"),
        ):
            with self.subTest(status=status), self.check_executor():
                await self.handlers["prune_reports"](FakeCall({**options, **request}))
            report = self.state["last_prune_reports"]
            self.assertFalse(report["preview_only"])
            self.assertEqual(report["status"], status)
            self.assertEqual(first.exists(), status != "executed")
            self.assertTrue(latest.exists())

    async def test_redirected_asm_folder_rejected_even_for_pruning_preview(self):
        alias = self.folder / "daily"
        self.folder = self.root / "other_integration"
        self.folder.mkdir()
        first = self.write("inventory_20260101_000000", {})
        latest = self.write("inventory_20260101_000001", {}, stamp=101)
        try:
            alias.symlink_to(self.folder, target_is_directory=True)
        except PermissionError:
            # Windows can deny creation of symlinks for unprivileged users.
            resolve = Path.resolve
            self.enterContext(patch.object(
                Path, "resolve", lambda path: self.folder if path == alias else resolve(path)
            ))
        for execute in (False, True):
            with self.subTest(execute=execute), self.check_executor(), self.assertRaises(fa.ServiceValidationError):
                await self.handlers["prune_reports"](FakeCall({
                    "output_dir": str(alias), "execute": execute, "confirm": True,
                    "keep_days": 0, "keep_latest": 1,
                }))
        self.assertTrue(first.exists() and latest.exists())
        self.assertEqual(self.hass.bus.events, [])

    async def test_private_paths_never_reach_a_parser_or_report_scan(self):
        private = self.root / ".storage"
        private.mkdir()
        (private / "inventory_1.json").write_text("{}", encoding="utf-8")
        for service, data in (
            ("apply_repair_plan", {"report_path": ".storage/inventory_1.json"}),
            ("rollback_apply_report", {"plan_path": str(private / "inventory_1.json")}),
            ("export_report", {"report_path": "private/../.storage/inventory_1.json"}),
            ("export_report", {"report_path": "not-a-report.yaml"}),
            ("export_report", {"output_dir": ".storage", "report_prefix": "inventory"}),
            ("diff_inventory", {"before_path": ".storage/before.json", "after_path": "after.json"}),
            ("prune_reports", {"output_dir": ".storage", "execute": True, "confirm": True}),
            ("audit_alexa_yaml", {"yaml_path": ".storage/example.yaml"}),
            ("build_native_discovery_preview", {"yaml_path": "secrets.yaml"}),
            ("build_semantic_device_model", {"scripts_path": ".storage/scripts.yaml"}),
            ("build_semantic_device_model", {"package_paths": [".storage/package.yaml"]}),
        ):
            with self.subTest(service=service, data=data), self.assertRaises(fa.ServiceValidationError):
                await self.handlers[service](FakeCall(data))
        with patch.object(Path, "glob", side_effect=AssertionError("Private folder scanned")):
            self.state[fa.CONF_OUTPUT_DIR] = ".storage"
            from alexa_surface_manager import panel
            with self.assertRaises(fa.ServiceValidationError):
                await panel._async_report_job(self.hass, panel._load_panel_data, {})
        self.assertEqual(self.hass.bus.events, [])

    async def test_files_linked_to_private_storage_are_rejected(self):
        private = self.root / ".storage"
        private.mkdir()
        original = private / "example.json"
        original.write_text("{}", encoding="utf-8")
        alias = self.folder / "inventory_1.json"
        try:
            alias.hardlink_to(original)
            (self.root / "example.yaml").hardlink_to(original)
        except PermissionError:
            # Windows may deny link creation. Feed the same link count to the
            # normal validators while keeping real file selection and reads.
            linked = {alias, self.root / "example.yaml"}
            for path in linked:
                if not path.exists():
                    path.write_text("{}", encoding="utf-8")
            lstat = Path.lstat

            def synthetic_link(path):
                info = lstat(path)
                return SimpleNamespace(st_mode=info.st_mode, st_nlink=2) if path in linked else info

            self.enterContext(patch.object(Path, "lstat", synthetic_link))
        for service, data in (
            ("apply_repair_plan", {"plan_path": str(alias)}),
            ("export_report", {"report_prefix": "inventory"}),
            ("audit_alexa_yaml", {"yaml_path": "example.yaml"}),
        ):
            with self.subTest(service=service), self.assertRaises(fa.ServiceValidationError):
                await self.handlers[service](FakeCall(data))
        from alexa_surface_manager import panel
        with self.assertRaises(fa.ServiceValidationError):
            await panel._async_report_job(self.hass, panel._load_panel_data, {})

    async def test_redirected_report_directory_cannot_point_to_storage(self):
        private = self.root / ".storage"
        private.mkdir()
        with patch.object(Path, "resolve", autospec=True, side_effect=lambda path: private if path == self.folder else path):
            with self.assertRaises(fa.ServiceValidationError):
                await self.handlers["diff_inventory"](FakeCall({}))
