"""Retired physical actions must fail closed even in reviewed, pinned plans."""

from datetime import datetime, timedelta, timezone
import hashlib
import importlib
from pathlib import Path
import unittest
from unittest.mock import AsyncMock, Mock, patch

from test_c3_confirm_gating import fa, FakeCall, _handlers, _make, _write_plan

p = importlib.import_module("alexa_surface_manager.physical_plan")
LEGACY = {"type": "adopt_ha_entity", "entity_id": "light.example", "expected_name": "Example"}
GROUP = {"type": "create_alexa_group", "group_name": "Example", "scope": "area"}


def plan(*actions):
    return {"physical_contract_version": 1,
            "expires_at": (datetime.now(timezone.utc) + timedelta(minutes=10)).isoformat(),
            "physical_actions": [{"type": a["type"], "payload": a} for a in actions]}


class PhysicalAdoptionTest(unittest.IsolatedAsyncioTestCase):
    async def test_only_supported_requests_reach_the_builder(self):
        client = Mock(async_create_group=AsyncMock())
        for request in (LEGACY, {"type": []}, {}, None):
            with self.subTest(request=request), self.assertRaisesRegex(p.HomeAssistantError, "Unsupported"):
                await p.build_physical_plan(None, client, [GROUP, request])
        client.async_create_group.assert_not_awaited()

    async def test_reject_entire_queued_plan_before_any_preview_or_write(self):
        client = Mock(async_create_group=AsyncMock())
        for execute in (False, True):
            with self.subTest(execute=execute), self.assertRaisesRegex(p.HomeAssistantError, "Invalid physical"):
                await p.apply_physical_plan(None, client, plan(GROUP, LEGACY), execute=execute, max_actions=2)
        client.async_create_group.assert_not_awaited()

    async def test_legacy_action_cannot_be_smuggled_inside_a_group_payload(self):
        for invalid in (LEGACY, None, [], {**GROUP, "scope": {}}, {**GROUP, "group_name": []}):
            queued = plan(GROUP, GROUP)
            queued["physical_actions"][1]["payload"] = invalid
            client = Mock(async_create_group=AsyncMock())
            with self.subTest(payload=invalid), self.assertRaises(p.HomeAssistantError):
                await p.apply_physical_plan(None, client, queued, execute=True, max_actions=2)
            client.async_create_group.assert_not_awaited()

    async def test_reviewed_hash_and_confirmation_cannot_reenable_retired_action(self):
        hass, client, directory, keep = _make()
        self.addCleanup(keep["_tmp"].cleanup)
        filename = _write_plan(directory, "build_repair_plan_physical.json", plan(GROUP, LEGACY))
        client.async_create_group = AsyncMock()
        call = FakeCall({"report_path": filename, "execute": True, "confirm": True,
                         "sections": ["physical_changes"],
                         "expected_source_hash": hashlib.sha256(Path(filename).read_bytes()).hexdigest()})
        with self.assertRaisesRegex(p.HomeAssistantError, "Invalid physical"):
            await _handlers(hass)[fa.SERVICE_APPLY_REPAIR_PLAN](call)
        client.async_create_group.assert_not_awaited()

    async def test_manual_yaml_step_blocks_mixed_execution_before_side_effects(self):
        client = Mock(async_create_group=AsyncMock())
        queued = plan({"type": "remove_room_mapping"}, GROUP)
        with patch.object(p, "apply_mapping_action", new=AsyncMock()) as apply:
            with self.assertRaisesRegex(p.HomeAssistantError, "manual_yaml_edit_required"):
                await p.apply_physical_plan(None, client, queued, execute=True, max_actions=2)
        apply.assert_not_awaited()
        client.async_create_group.assert_not_awaited()
