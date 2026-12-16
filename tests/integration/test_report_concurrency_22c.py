"""Concurrent report publication uses the real executor and synthetic payloads."""

import asyncio
from datetime import datetime
import json
from pathlib import Path
import tempfile
from threading import Barrier, Event
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from test_c3_confirm_gating import FakeHass
from alexa_surface_manager import client, panel
from alexa_surface_manager.panel_evidence import capture_panel_report


class ConcurrentReports(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        root = tempfile.TemporaryDirectory()
        self.addCleanup(root.cleanup)
        self.directory = Path(root.name).resolve() / "reports"
        hass = FakeHass(root.name)
        hass.async_add_executor_job = asyncio.to_thread
        self.clients = [client.AlexaCloudClient(hass) for _ in range(2)]
        frozen = datetime(2026, 1, 1, 12)
        self.enterContext(patch.object(client, "datetime", SimpleNamespace(now=lambda: frozen)))
        ns = int(frozen.timestamp()) * 1_000_000_000
        self.enterContext(patch.object(client, "time", SimpleNamespace(time_ns=lambda: ns)))
        self.enterContext(patch.object(client, "_last_report_ns", 0))

    async def write(self, index):
        payload = {"index": index, "label": "Caffè"}
        with capture_panel_report("inventory") as evidence:
            path = Path(await self.clients[index % 2].async_write_report("inventory", payload, "reports"))
            self.assertEqual(evidence.file, path.name)
            self.assertEqual(evidence.report, payload)
            return path

    async def test_same_second_bursts_preserve_each_payload_and_latest_order(self):
        gate = Barrier(4, timeout=10)
        write_text = Path.write_text

        def simultaneous(path, text, **kwargs):
            gate.wait()
            return write_text(path, text, **kwargs)

        with patch.object(Path, "write_text", simultaneous):
            paths = await asyncio.gather(*(self.write(i) for i in range(12)))
        self.assertEqual(len(set(paths)), 12)
        for i, path in enumerate(paths):
            self.assertEqual(json.loads(path.read_text(encoding="utf-8")), {"index": i, "label": "Caffè"})
        expected = [self.directory / "inventory_20260101_120000.json"]
        expected.extend(self.directory / f"inventory_20260101_120000_{i}.json" for i in range(2, 13))
        self.assertCountEqual(self.directory.iterdir(), expected)
        self.assertEqual(sorted(paths, key=lambda p: p.stat().st_mtime), expected)
        self.assertEqual(panel._latest_report(self.directory, "inventory"), expected[-1])
        latest, _ = panel._inventory_snapshot(self.directory, expected[-1].name)
        self.assertEqual(latest, expected[-1])

    async def test_partial_file_stays_invisible_until_publish(self):
        previous = await self.write(0)
        started, resume = Event(), Event()
        write_text = Path.write_text

        def pause(path, text, **kwargs):
            write_text(path, "{", **kwargs)
            started.set()
            if not resume.wait(10):
                raise TimeoutError("Reader did not complete")
            return write_text(path, text, **kwargs)

        with patch.object(Path, "write_text", pause):
            pending = asyncio.create_task(self.write(1))
            try:
                self.assertTrue(await asyncio.to_thread(started.wait, 10))
                self.assertEqual(list(self.directory.glob("*.json")), [previous])
            finally:
                resume.set()
                published = await pending
        self.assertEqual(panel._latest_report(self.directory, "inventory"), published)
        self.assertCountEqual(self.directory.iterdir(), [previous, published])

    async def test_failed_publication_never_issues_evidence_or_leaves_partial_files(self):
        previous = await self.write(0)
        original = previous.read_bytes()
        for failure in (patch.object(Path, "write_text", side_effect=OSError),
                        patch.object(client.os, "replace", side_effect=OSError)):
            with failure, capture_panel_report("inventory") as evidence:
                with self.assertRaises(OSError):
                    await self.clients[0].async_write_report("inventory", {"index": 1}, "reports")
            self.assertFalse(evidence.file)
            self.assertIsNone(evidence.report)
            self.assertEqual(list(self.directory.iterdir()), [previous])
            self.assertEqual(previous.read_bytes(), original)
