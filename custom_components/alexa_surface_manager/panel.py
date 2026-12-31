"""Small HTTP panel/API for AlexaSurfaceManager."""

from __future__ import annotations

import heapq
import json
import os
import re
import secrets
import time
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any

from aiohttp import web
import yaml

from homeassistant.components.http import HomeAssistantView
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError, Unauthorized
from homeassistant.helpers import area_registry, device_registry, entity_registry

from .client import (
    _graphql_errors_indicate_auth, require_masked_device_inventory, stable_mask,
    validate_device_change, validate_entity_id_selector,
    session_unavailable, validate_group_rename, validate_selector_text,
)
from .panel_evidence import PanelRejected, capture_panel_report, revision
from .policy_render import POLICY_KEY_META
from .policy_paths import fixed_policy_path
from .report_helpers import ServiceValidationError, _report_directory, _report_mtime
from .service_handlers_inventory import LAST_INVENTORY_FAILED
from .const import (
    DATA_CLIENT,
    DATA_PANEL_REGISTERED,
    CONF_OUTPUT_DIR,
    DATA_DIAGNOSTICS_COORDINATOR,
    DEFAULT_OUTPUT_DIR,
    DOMAIN,
    SERVICE_ADD_ENDPOINT_TO_GROUP,
    SERVICE_APPLY_ALEXA_YAML_PLAN,
    SERVICE_APPLY_AUTOFIX_PLAN,
    SERVICE_APPLY_HA_AREA_SUGGESTIONS,
    SERVICE_APPLY_POLICY,
    SERVICE_APPLY_REPAIR_PLAN,
    SERVICE_APPLY_SEMANTIC_POLICY,
    SERVICE_AUDIT_ALEXA_TO_HA,
    SERVICE_AUDIT_ALEXA_YAML,
    SERVICE_AUDIT_COMPLEX_DEVICES,
    SERVICE_BUILD_YAML_EDITOR,
    SERVICE_CHECK_ALEXA_SESSION,
    SERVICE_BUILD_ATTENTION_REPORT,
    SERVICE_BUILD_ALEXA_YAML_PLAN,
    SERVICE_BUILD_POST_DISCOVERY_DRIFT,
    SERVICE_BUILD_POLICY_EDITOR,
    SERVICE_BUILD_APPROVED_POLICY_PLAN,
    SERVICE_BUILD_YAML_CLEANUP_PLAN,
    SERVICE_BUILD_APPROVED_YAML_PLAN,
    SERVICE_BUILD_SEMANTIC_YAML_PLAN,
    SERVICE_BUILD_RENAME_ADVISOR,
    SERVICE_BUILD_HOMELESS_TRIAGE,
    SERVICE_BUILD_AUTOFIX_PLAN,
    SERVICE_BUILD_REPAIR_PLAN,
    SERVICE_BUILD_ROOM_ASSIGNMENT_EDITOR,
    SERVICE_BUILD_ROOM_SYNC_PLAN,
    SERVICE_BUILD_ROOM_MEMBERSHIP_EDITOR,
    SERVICE_BUILD_SEMANTIC_DEVICE_MODEL,
    SERVICE_BUILD_MASTER_FEATURE_WIZARD,
    SERVICE_BUILD_MASTER_FEATURE_CREATE_PLAN,
    SERVICE_BUILD_NATIVE_DISCOVERY_PREVIEW,
    SERVICE_BUILD_NATIVE_READINESS_REPORT,
    SERVICE_BUILD_NATIVE_DIRECTIVE_PLAN,
    SERVICE_BUILD_NATIVE_HANDLER_FIXTURES,
    SERVICE_BUILD_NATIVE_DISPATCH_DRY_RUN,
    SERVICE_BUILD_NATIVE_STATE_REPORT_PREVIEW,
    SERVICE_BUILD_VOICE_COMMAND_REPORT,
    SERVICE_BUILD_VOICE_READY_REPORT,
    SERVICE_BUILD_VOICE_SURFACE_REPORT,
    SERVICE_RUN_VOICE_READY_CHECK,
    SERVICE_VALIDATE_SEMANTIC_POLICY,
    SERVICE_DELETE_GROUP,
    SERVICE_DIFF_INVENTORY,
    SERVICE_EXPORT_REPORT,
    SERVICE_PRUNE_REPORTS,
    SERVICE_LIST_ROOMS,
    SERVICE_REFRESH_INVENTORY,
    SERVICE_REMOVE_ENDPOINT_FROM_GROUP,
    SERVICE_RENAME_ENDPOINT,
    SERVICE_RENAME_GROUP,
    SERVICE_RENDER_ALEXA_YAML,
    SERVICE_RENDER_POLICY,
    SERVICE_RENDER_SEMANTIC_POLICY,
    SERVICE_ROLLBACK_APPLY_REPORT,
    SERVICE_START_DISCOVERY,
    SERVICE_SUGGEST_HA_AREAS_FROM_ALEXA,
    SERVICE_SYNC_ROOMS_FROM_HA_AREAS,
    SERVICE_VALIDATE_POLICY,
)

MAX_PANEL_ROWS = 250
INVENTORY_REPORT_PREFIX = "inventory"

PANEL_REPORTS = {
    SERVICE_EXPORT_REPORT: ("format",),
    INVENTORY_REPORT_PREFIX: ("endpoints", "groups", "members"),
    SERVICE_CHECK_ALEXA_SESSION: ("errors",),
    SERVICE_AUDIT_ALEXA_TO_HA: (
        "ha_area_mismatches",
        "ha_area_missing",
        "ha_entity_missing",
        "external_endpoints_in_rooms",
        "allowed_external_endpoints_in_rooms",
        "unknown_members",
        "homeless_endpoints",
        "ignored_homeless_endpoints",
        "empty_groups",
        "meta_groups",
        "rows",
    ),
    SERVICE_BUILD_REPAIR_PLAN: ("findings", "physical_actions", "physical_contract_version", "expires_at"),
    SERVICE_BUILD_ROOM_SYNC_PLAN: ("safe_actions", "manual_review_actions", "blocked_actions"),
    SERVICE_BUILD_AUTOFIX_PLAN: ("safe_actions", "manual_review_actions", "blocked_actions"),
    SERVICE_DIFF_INVENTORY: (
        "endpoints_added",
        "endpoints_removed",
        "endpoints_renamed",
        "endpoints_changed",
        "groups_added",
        "groups_removed",
        "groups_renamed",
        "groups_changed",
        "memberships_added",
        "memberships_removed",
        "endpoint_room_changes",
    ),
    SERVICE_BUILD_POST_DISCOVERY_DRIFT: ("rows",),
    SERVICE_BUILD_ATTENTION_REPORT: (
        "optional_unavailable_sources",
        "rows", "quick_actions", "sources", "schema_version", "canonical",
        "findings", "history", "information", "complete", "missing_sources",
        "stale_sources", "partial_sources", "coverage", "freshness",
    ),
    SERVICE_PRUNE_REPORTS: ("results",),
    SERVICE_LIST_ROOMS: ("empty_groups", "duplicate_group_names"),
    SERVICE_BUILD_ROOM_MEMBERSHIP_EDITOR: ("rows", "groups"),
    SERVICE_BUILD_ROOM_ASSIGNMENT_EDITOR: ("rows",),
    SERVICE_AUDIT_COMPLEX_DEVICES: (
        "duplicate_logical_devices",
        "color_capable_lights",
        "color_capable_policy",
        "color_capable_by_manufacturer",
    ),
    SERVICE_VALIDATE_SEMANTIC_POLICY: ("rows", "errors", "warnings"),
    SERVICE_BUILD_SEMANTIC_DEVICE_MODEL: ("rows", "suggested_actions"),
    SERVICE_BUILD_MASTER_FEATURE_WIZARD: ("rows",),
    SERVICE_BUILD_MASTER_FEATURE_CREATE_PLAN: ("rows",),
    SERVICE_BUILD_NATIVE_DISCOVERY_PREVIEW: ("rows", "event"),
    SERVICE_BUILD_NATIVE_READINESS_REPORT: ("rows", "interface_rows", "suggested_actions"),
    SERVICE_BUILD_NATIVE_STATE_REPORT_PREVIEW: ("rows", "state_rows"),
    SERVICE_BUILD_NATIVE_DIRECTIVE_PLAN: ("rows", "directive_rows", "state_rows", "suggested_actions"),
    SERVICE_BUILD_NATIVE_HANDLER_FIXTURES: ("rows", "fixture_rows", "skipped_rows"),
    SERVICE_BUILD_NATIVE_DISPATCH_DRY_RUN: ("rows", "dispatch_rows", "errors"),
    SERVICE_AUDIT_ALEXA_YAML: (
        "entity_config_missing",
        "entity_config_orphans",
        "ha_entity_missing",
        "alexa_endpoint_missing",
        "name_mismatches",
        "display_category_mismatches",
        "duplicate_include_entities",
        "excluded_included_entities",
        "rows",
    ),
    SERVICE_BUILD_YAML_EDITOR: ("rows", "action_rows", "source_plan_path"),
    SERVICE_BUILD_ALEXA_YAML_PLAN: ("safe_actions", "manual_review_actions", "blocked_actions"),
    SERVICE_BUILD_YAML_CLEANUP_PLAN: ("safe_actions", "manual_review_actions", "blocked_actions"),
    SERVICE_BUILD_SEMANTIC_YAML_PLAN: ("safe_actions", "manual_review_actions", "blocked_actions"),
    SERVICE_BUILD_APPROVED_YAML_PLAN: ("safe_actions", "manual_review_actions", "blocked_actions"),
    SERVICE_RENDER_ALEXA_YAML: ("rows",),
    SERVICE_RENDER_SEMANTIC_POLICY: ("rows", "rendered_yaml"),
    SERVICE_APPLY_SEMANTIC_POLICY: ("results", "errors"),
    SERVICE_BUILD_VOICE_READY_REPORT: (
        "optional_unavailable_sources",
        "rows", "sources", "schema_version", "canonical", "findings", "history",
        "information", "complete", "missing_sources", "stale_sources", "partial_sources",
        "coverage", "freshness",
    ),
    SERVICE_RUN_VOICE_READY_CHECK: ("results",),
    SERVICE_BUILD_VOICE_SURFACE_REPORT: ("rooms", "rows", "homeless_endpoints"),
    SERVICE_BUILD_VOICE_COMMAND_REPORT: ("room_summaries", "rows"),
    SERVICE_BUILD_HOMELESS_TRIAGE: ("rows", "suggested_ignore_entries"),
    SERVICE_BUILD_RENAME_ADVISOR: ("endpoint_rows", "group_rows"),
    SERVICE_VALIDATE_POLICY: ("errors", "warnings", "unknown_keys", "invalid_values", "legacy_keys", "stale_entries"),
    SERVICE_BUILD_POLICY_EDITOR: ("rows", "empty_keys", "suggested_entries", "errors", "warnings"),
    SERVICE_RENDER_POLICY: ("rows", "rendered_yaml", "warnings", "invalid_values", "unknown_keys"),
    SERVICE_BUILD_APPROVED_POLICY_PLAN: ("rows", "rendered_yaml", "warnings", "invalid_values", "unknown_keys"),
    SERVICE_APPLY_POLICY: ("results", "errors", "status", "recommended_expected_source_hash"),
    SERVICE_APPLY_REPAIR_PLAN: ("results",),
    SERVICE_APPLY_ALEXA_YAML_PLAN: ("results", "status", "recommended_expected_source_hash", "manual_edit_required", "edits"),
    SERVICE_APPLY_AUTOFIX_PLAN: ("results",),
    SERVICE_APPLY_HA_AREA_SUGGESTIONS: ("results",),
    SERVICE_ROLLBACK_APPLY_REPORT: ("results",),
    SERVICE_DELETE_GROUP: ("rows",),
    SERVICE_START_DISCOVERY: (),
    SERVICE_RENAME_ENDPOINT: ("rows",),
    SERVICE_RENAME_GROUP: ("rows",),
    SERVICE_ADD_ENDPOINT_TO_GROUP: ("rows",),
    SERVICE_REMOVE_ENDPOINT_FROM_GROUP: ("rows",),
    SERVICE_SYNC_ROOMS_FROM_HA_AREAS: ("rows",),
    SERVICE_SUGGEST_HA_AREAS_FROM_ALEXA: ("rows",),
}

PANEL_ACTION_SERVICES = {
    SERVICE_REFRESH_INVENTORY,
    SERVICE_CHECK_ALEXA_SESSION,
    SERVICE_START_DISCOVERY,
    SERVICE_DIFF_INVENTORY,
    SERVICE_BUILD_POST_DISCOVERY_DRIFT,
    SERVICE_EXPORT_REPORT,
    SERVICE_PRUNE_REPORTS,
    SERVICE_VALIDATE_POLICY,
    SERVICE_BUILD_POLICY_EDITOR,
    SERVICE_RENDER_POLICY,
    SERVICE_BUILD_APPROVED_POLICY_PLAN,
    SERVICE_APPLY_POLICY,
    SERVICE_LIST_ROOMS,
    SERVICE_BUILD_ROOM_MEMBERSHIP_EDITOR,
    SERVICE_BUILD_ROOM_ASSIGNMENT_EDITOR,
    SERVICE_AUDIT_COMPLEX_DEVICES,
    SERVICE_VALIDATE_SEMANTIC_POLICY,
    SERVICE_BUILD_SEMANTIC_DEVICE_MODEL,
    SERVICE_BUILD_MASTER_FEATURE_WIZARD,
    SERVICE_BUILD_MASTER_FEATURE_CREATE_PLAN,
    SERVICE_BUILD_NATIVE_DISCOVERY_PREVIEW,
    SERVICE_BUILD_NATIVE_READINESS_REPORT,
    SERVICE_BUILD_NATIVE_DIRECTIVE_PLAN,
    SERVICE_BUILD_NATIVE_HANDLER_FIXTURES,
    SERVICE_BUILD_NATIVE_DISPATCH_DRY_RUN,
    SERVICE_BUILD_NATIVE_STATE_REPORT_PREVIEW,
    SERVICE_AUDIT_ALEXA_YAML,
    SERVICE_BUILD_YAML_EDITOR,
    SERVICE_BUILD_ALEXA_YAML_PLAN,
    SERVICE_BUILD_YAML_CLEANUP_PLAN,
    SERVICE_BUILD_SEMANTIC_YAML_PLAN,
    SERVICE_BUILD_APPROVED_YAML_PLAN,
    SERVICE_RENDER_ALEXA_YAML,
    SERVICE_RENDER_SEMANTIC_POLICY,
    SERVICE_APPLY_SEMANTIC_POLICY,
    SERVICE_BUILD_VOICE_READY_REPORT,
    SERVICE_BUILD_ATTENTION_REPORT,
    SERVICE_RUN_VOICE_READY_CHECK,
    SERVICE_BUILD_VOICE_SURFACE_REPORT,
    SERVICE_BUILD_VOICE_COMMAND_REPORT,
    SERVICE_BUILD_HOMELESS_TRIAGE,
    SERVICE_BUILD_RENAME_ADVISOR,
    SERVICE_AUDIT_ALEXA_TO_HA,
    SERVICE_BUILD_ROOM_SYNC_PLAN,
    SERVICE_BUILD_REPAIR_PLAN,
    SERVICE_BUILD_AUTOFIX_PLAN,
    SERVICE_APPLY_REPAIR_PLAN,
    SERVICE_APPLY_ALEXA_YAML_PLAN,
    SERVICE_APPLY_AUTOFIX_PLAN,
    SERVICE_APPLY_HA_AREA_SUGGESTIONS,
    SERVICE_ROLLBACK_APPLY_REPORT,
    SERVICE_DELETE_GROUP,
    SERVICE_ADD_ENDPOINT_TO_GROUP,
    SERVICE_REMOVE_ENDPOINT_FROM_GROUP,
    SERVICE_RENAME_ENDPOINT,
    SERVICE_RENAME_GROUP,
    SERVICE_SYNC_ROOMS_FROM_HA_AREAS,
    SERVICE_SUGGEST_HA_AREAS_FROM_ALEXA,
}

PANEL_ACTION_FIELDS = {
    "physical_changes",
    "allow_delete_groups",
    "allow_delete",
    "allow_multiple",
    "actions",
    "approval_note",
    "after_path",
    "before_path",
    "commands",
    "confirm",
    "area",
    "domains",
    "display_category",
    "endpoint_id",
    "entity_id",
    "entries",
    "expected_current_name",
    "format",
    "group_id",
    "group_name",
    "include_delete_groups",
    "include_empty_groups",
    "include_external",
    "include_manual_review",
    "include_snapshot",
    "include_suggestions",
    "ignore_path",
    "keep_days",
    "keep_latest",
    "manufacturer",
    "master_entity",
    "max_actions",
    "name",
    "new_name",
    "output_dir",
    "package_paths",
    "package_path",
    "pams_partner_id",
    "plan_path",
    "power_entity",
    "prefixes",
    "report_prefix",
    "report_path",
    "request_id",
    "remove_wrong_groups",
    "rooms",
    "sections",
    "semantic_policy_path",
    "scripts_path",
    "skill_id",
    "skill_stage",
    "feature_entity",
    "supported_features",
    "triage_report_path",
    "yaml_path",
}

FORCE_DRY_RUN_SERVICES = {
    SERVICE_APPLY_AUTOFIX_PLAN,
    SERVICE_APPLY_ALEXA_YAML_PLAN,
    SERVICE_APPLY_POLICY,
    SERVICE_APPLY_SEMANTIC_POLICY,
    SERVICE_APPLY_HA_AREA_SUGGESTIONS,
    SERVICE_APPLY_REPAIR_PLAN,
    SERVICE_ROLLBACK_APPLY_REPORT,
    SERVICE_PRUNE_REPORTS,
    SERVICE_DELETE_GROUP,
    SERVICE_ADD_ENDPOINT_TO_GROUP,
    SERVICE_REMOVE_ENDPOINT_FROM_GROUP,
    SERVICE_RENAME_ENDPOINT,
    SERVICE_RENAME_GROUP,
    SERVICE_SYNC_ROOMS_FROM_HA_AREAS,
}

PANEL_EXECUTE_SERVICES = {
    SERVICE_ADD_ENDPOINT_TO_GROUP,
    SERVICE_REMOVE_ENDPOINT_FROM_GROUP,
    SERVICE_RENAME_ENDPOINT,
    SERVICE_RENAME_GROUP,
}

PANEL_EXECUTE_CONFIRMATION = "EXECUTE"
_HTTP_ROUTES = f"{DOMAIN}.http_routes"


async def async_register_panel_views(hass: HomeAssistant) -> None:
    """Keep routes for the HTTP server lifetime, and the sidebar for the active setup."""
    if hass.data.get(_HTTP_ROUTES) is not hass.http:
        hass.http.register_view(AlexaSurfaceManagerSummaryView())
        hass.http.register_view(AlexaSurfaceManagerPanelDataView())
        hass.http.register_view(AlexaSurfaceManagerPanelActionView())
        hass.http.register_view(AlexaSurfaceManagerPanelView())
        hass.http.register_view(AlexaSurfaceManagerPanelModuleView())
        hass.data[_HTTP_ROUTES] = hass.http
    await _async_register_sidebar_panel(hass)


def async_unregister_panel(hass: HomeAssistant) -> None:
    """Disable the retained HTTP handlers and detach the sidebar."""
    if not hass.data.get(DOMAIN, {}).pop(DATA_PANEL_REGISTERED, False):
        return
    try:
        from homeassistant.components import frontend
    except ImportError:
        return
    frontend.async_remove_panel(hass, "alexa-surface-manager")


def _active_client(hass: HomeAssistant) -> Any:
    """HTTP routes survive removal in HA. An inactive installation serves nothing."""
    state = hass.data.get(DOMAIN, {})
    client = state.get(DATA_CLIENT)
    if not state.get(DATA_PANEL_REGISTERED) or client is None:
        raise web.HTTPNotFound()
    return client


def _require_same_client(hass: HomeAssistant, client: Any) -> None:
    """Never cross a reload or an account change while awaiting request data."""
    if _active_client(hass) is not client:
        raise web.HTTPConflict(reason="Integration reloaded")


async def _async_register_sidebar_panel(hass: HomeAssistant) -> None:
    """Let the HA frontend supply the current authenticated request method."""
    from homeassistant.components import panel_custom

    await panel_custom.async_register_panel(
        hass,
        webcomponent_name="alexa-surface-manager-panel",
        sidebar_title="Alexa Surface Manager",
        sidebar_icon="mdi:home-automation",
        frontend_url_path="alexa-surface-manager",
        module_url="/api/alexa_surface_manager/panel.js",
        require_admin=True,
    )


def _summary(hass: HomeAssistant) -> dict[str, Any]:
    coordinator = hass.data.get(DOMAIN, {}).get(DATA_DIAGNOSTICS_COORDINATOR)
    data = getattr(coordinator, "data", None) if coordinator is not None else None
    return data if isinstance(data, dict) else {}


async def _async_report_job(hass: HomeAssistant, job: Any, *args: Any) -> Any:
    """Validate the configured report directory in the same worker as the read."""
    output_dir = str(hass.data.get(DOMAIN, {}).get(CONF_OUTPUT_DIR) or DEFAULT_OUTPUT_DIR)
    root = Path(hass.config.path())

    def run() -> Any:
        return job(_report_directory(root, output_dir), *args)

    return await hass.async_add_executor_job(run)


def _session_reading(payload: dict[str, Any]) -> str:
    """Classify a session report without sending exceptions or Amazon messages."""
    status = payload.get("http_status")
    failure = str(payload.get("error") or "")
    errors = payload.get("errors")
    rows = [item for item in errors if isinstance(item, dict)] if isinstance(errors, list) else []
    if (status == 429 or failure.startswith("Alexa throttled the ")
            or any(isinstance(row.get("extensions"), dict)
                   and row["extensions"].get("errorCode") == "UNOFFICIAL_CLIENT_TOO_MANY_REQUESTS"
                   for row in rows)):
        return "rate_limited"
    if (status in (401, 403)
            or failure.startswith(("Alexa session expired or unauthorized", "Alexa session unavailable:"))
            or _graphql_errors_indicate_auth([
                row for row in rows if isinstance(row.get("extensions", {}), dict)
            ])):
        return "expired"
    if (payload.get("ok") is True and payload.get("status") == "ok" and status in (None, 200)
            and not failure and not errors):
        return "ok"
    return "error" if payload else "unknown"


def _read_light_bindings(config_dir: str) -> list[tuple[str, str, str]] | None:
    """Read the active policy off the event loop. Never infer wiring from names."""
    from .semantic_model import semantic_models_from_policy_payload, semantic_policy_shape_errors

    try:
        path = fixed_policy_path(Path(config_dir), None, "semantic_devices.yaml")
        payload = yaml.safe_load(path.read_text(encoding="utf-8-sig"))
        if not isinstance(payload, dict) or semantic_policy_shape_errors(payload):
            return None
        rows, errors = semantic_models_from_policy_payload(payload, source_path="policy")
    except FileNotFoundError:
        return []
    except (HomeAssistantError, OSError, RuntimeError, UnicodeError, yaml.YAMLError, ValueError, TypeError, RecursionError):
        return None
    if errors:
        return None
    counts = Counter(row["master_entity"] for row in rows)
    bindings = []
    for row in rows:
        master = row["master_entity"]
        powers, bulbs = row["power_entities"], row["feature_entities"]
        if counts[master] != 1 or len(powers) != 1 or len(bulbs) != 1:
            continue
        power, bulb = powers[0], bulbs[0]
        if (len({master, power, bulb}) == 3 and re.fullmatch(r"light\.[a-z0-9_]+", master)
                and re.fullmatch(r"light\.[a-z0-9_]+", bulb) and re.fullmatch(r"(light|switch)\.[a-z0-9_]+", power)):
            bindings.append((master, power, bulb))
    return bindings


def _light_report(state: Any) -> tuple[str | None, float | None]:
    """Return only the switch value and its HA report time, never attributes."""
    value = getattr(state, "state", None)
    stamp = getattr(state, "last_reported", None)
    return (value if value in ("on", "off") else None,
            stamp.timestamp() if isinstance(stamp, datetime) else None)


def _light_snapshot(hass: HomeAssistant, bindings: list[tuple[str, str, str]] | None) -> dict[str, Any]:
    """Read local states only. An open relay takes precedence over a cached bulb."""
    runtime = hass.data[DOMAIN]
    now = time.time()
    previous = runtime.get("_light_observations", {})
    observations = {}
    rows = []
    for master, power, bulb in bindings or ():
        relay = hass.states.get(power)
        lamp = hass.states.get(bulb)
        switch, _ = _light_report(relay)
        value, stamp = _light_report(lamp)
        changed = getattr(relay, "last_changed", None)
        since = changed.timestamp() if isinstance(changed, datetime) else None
        key = (master, power, bulb)
        # Retain only the most recent on/off sample seen by this installation,
        # in memory, while the same binding and entity still exist.
        sample = previous.get(key) if lamp is not None else None
        estimated = bool(lamp and lamp.attributes.get("assumed_state"))
        restored = bool(lamp and lamp.attributes.get("restored"))
        if (value and not estimated and not restored and stamp is not None
                and stamp <= now and (not sample or stamp >= sample[1])):
            sample = (value, stamp)
        if sample:
            observations[key] = sample
        if not switch or relay.attributes.get("assumed_state") or relay.attributes.get("restored"):
            status = "power_unknown"
        elif switch == "off":
            status = "power_off"
        elif not value:
            status = "bulb_unavailable"
        elif (since is None or stamp is None or not since < stamp <= now
              or restored or (sample and stamp < sample[1])):
            status = "waiting"
        elif estimated:
            status = "estimated"
        else:
            status = "reported"
        rows.append({
            "master_entity": master, "status": status,
            "estimate": value if status == "estimated" else None,
            "bulb_state": sample[0] if sample else None,
            "reported_at": sample[1] if sample else None,
        })
    runtime["_light_observations"] = observations
    return {"available": bindings is not None, "checked_at": now, "rows": rows}


def _light_candidates(hass: HomeAssistant) -> dict[str, list[Any]]:
    """Offer local components to the admin wizard, independently of Alexa inventory."""
    result: dict[str, list[Any]] = {"switches": [], "lights": [], "scripts": []}
    states = getattr(getattr(hass, "states", None), "async_all", None)
    if not callable(states):
        return result
    from . import _ha_area_for_entity, _registry_item, _registry_value

    entities = entity_registry.async_get(hass)
    devices = device_registry.async_get(hass)
    areas = area_registry.async_get(hass)
    for domain, key in (("switch", "switches"), ("light", "lights")):
        for state in states(domain):
            entity_id = state.entity_id
            if not re.fullmatch(domain + r"\.[a-z0-9_]+", entity_id):
                continue
            attrs = state.attributes
            entry = _registry_item(entities, "async_get", "entities", entity_id)
            area, _ = _ha_area_for_entity(entity_id, entities, devices, areas)
            row = {
                "entity_id": entity_id, "name": attrs.get("friendly_name") or entity_id,
                "area": area, "platform": _registry_value(entry, "platform"),
                "available": state.state not in ("unknown", "unavailable"),
            }
            if domain == "light":
                modes = attrs.get("supported_color_modes")
                row["color_modes"] = sorted(m for m in modes if isinstance(m, str)) if isinstance(
                    modes, (list, tuple, set, frozenset)
                ) else []
            result[key].append(row)
        result[key].sort(key=lambda row: (str(row["name"]).casefold(), row["entity_id"]))
    helpers = {
        "script.matter_shelly_master_on", "script.matter_shelly_master_off",
        "script.matter_shelly_master_set_level", "script.matter_shelly_master_set_temperature",
        "script.matter_shelly_master_set_hs", "script.matter_shelly_master_set_rgb",
    }
    result["scripts"] = sorted(
        state.entity_id for state in states("script")
        if state.entity_id in helpers and state.state not in ("unknown", "unavailable")
    )
    return result


_HISTORY_LIMIT = 8


def _panel_report_index(report_dir: Path) -> dict[str, list[tuple[int, int, Path]]]:
    """Scan once and retain only the newest files for each panel report."""
    index: dict[str, list[tuple[int, int, Path]]] = {prefix: [] for prefix in PANEL_REPORTS}
    for order, path in enumerate(report_dir.glob("*.json")):
        # Match every "<prefix>_*.json" filter, including overlapping prefixes.
        name = os.path.normcase(path.stem)
        stamp = None
        for position, char in enumerate(name):
            if char != "_" or (entries := index.get(name[:position])) is None:
                continue
            if stamp is None:
                stamp = _report_mtime(path)
            # As with max() and nlargest(), the first file wins a tie.
            record = (stamp, -order, path)
            if len(entries) < _HISTORY_LIMIT:
                heapq.heappush(entries, record)
            else:
                heapq.heappushpop(entries, record)
    for entries in index.values():
        entries.sort(reverse=True)
    return index


def _load_panel_data(
    report_dir: Path, summary: dict[str, Any], observations: dict[str, Any] | None = None,
) -> dict[str, Any]:
    reports: dict[str, Any] = {}
    index = _panel_report_index(report_dir)
    for prefix, sections in PANEL_REPORTS.items():
        paths = [path for _, _, path in index[prefix]]
        if not paths:
            reports[prefix] = {"available": False}
            continue
        report_path = paths[0]
        _report_mtime(report_path)  # Recheck file safety after scanning the directory.
        payload = _read_json(report_path)
        reports[prefix] = {
            "available": True,
            "path": str(report_path),
            "file": report_path.name,
            "revision": revision(payload),
            "generated_at": payload.get("generated_at"),
            "counts": payload.get("counts") if isinstance(payload.get("counts"), dict) else {},
            "status_counts": payload.get("status_counts") if isinstance(payload.get("status_counts"), dict) else {},
            "observation": {
                "matched": payload.get("matched") if type(payload.get("matched")) is int else None,
                "reason": payload.get("reason") if payload.get("reason") in (
                    "missing_skill_id", "execute_requires_confirm_true", "not_enough_inventory_reports",
                    "alexa_yaml_missing", "missing_snapshot", "missing_native_snapshot",
                ) else "",
                "status": str(payload.get("status") or "")[:120],
                "execute": payload.get("execute") if isinstance(payload.get("execute"), bool) else None,
                "dry_run": payload.get("dry_run") if isinstance(payload.get("dry_run"), bool) else None,
                "ok": payload.get("ok") if isinstance(payload.get("ok"), bool) else None,
                "has_errors": bool(payload.get("errors") or payload.get("error")),
            },
            "history": _report_history(report_dir, prefix, snapshot=(paths, payload)),
            "truncated_sections": [section for section in sections if _section_is_truncated(payload.get(section))],
            "max_panel_rows": MAX_PANEL_ROWS,
            "data": {section: _limit_section(payload.get(section)) for section in sections},
        }
        # A previous account may have used the same report directory. Only
        # observations from this runtime can confirm the current reading.
        if observations and prefix in observations:
            reports[prefix]["from_runtime"] = bool(payload and observations[prefix] == payload)
        if prefix == SERVICE_LIST_ROOMS:
            # The full report includes members. The result list only needs public labels and counts.
            groups = payload.get("groups")
            if isinstance(groups, list):
                reports[prefix]["data"]["groups"] = [
                    {key: group.get(key) for key in ("name", "member_count", "child_group_count")}
                    for group in groups[:MAX_PANEL_ROWS] if isinstance(group, dict)
                ]
                if len(groups) > MAX_PANEL_ROWS:
                    reports[prefix]["truncated_sections"].append("groups")
        elif prefix == SERVICE_EXPORT_REPORT:
            reports[prefix]["data"]["artifact_name"] = Path(str(payload.get("export_path") or "")).name
        elif prefix == "check_alexa_session":
            reading = _session_reading(payload)
            reports[prefix]["session_state"] = reading
            reports[prefix]["data"]["errors"] = (
                [{"extensions": {"errorCode": "UNOFFICIAL_CLIENT_TOO_MANY_REQUESTS"}}]
                if reading == "rate_limited" else []
            )
        elif prefix == INVENTORY_REPORT_PREFIX:
            reports[prefix]["data"] = _inventory_slice(payload, 0)
            status = payload.get("query_status")
            counts = reports[prefix]["counts"]
            good = (
                payload.get("complete", True) is True and payload.get("ok", True) is True
                and not (payload.get("error") or payload.get("errors"))
                and str(payload.get("status") or "").lower() in ("", "ok", "success", "complete")
            )
            endpoints = status.get("endpoints") if isinstance(status, dict) else None
            reports[prefix]["endpoints_complete"] = bool(
                good and isinstance(payload.get("endpoints"), list)
                and type(counts.get("endpoints")) is int and counts["endpoints"] == len(payload["endpoints"])
                and isinstance(endpoints, dict) and endpoints.get("ok") is True
                and endpoints.get("status") == 200 and not endpoints.get("errors")
            )
            query = status.get("device_groups") if isinstance(status, dict) else None
            reports[prefix]["groups_complete"] = bool(
                good and isinstance(payload.get("groups"), list)
                and type(counts.get("groups")) is int and counts["groups"] == len(payload["groups"])
                and isinstance(query, dict) and query.get("ok") is True and query.get("status") == 200
                and not query.get("errors") and status.get("device_groups_complete") is True
                and status.get("device_groups_next_token_present") is False
            )
    workflow = reports.get("run_voice_ready_check", {})
    for row in workflow.get("data", {}).get("results") or ():
        if not isinstance(row, dict):
            continue
        service = row.get("service")
        if row.get("status") not in {"OPTIONAL_UNAVAILABLE", "ERROR", "FAILED", "SKIPPED"} and not (
            service == "refresh_inventory" and row.get("status") == "BLOCKED"
        ):
            continue
        key = "inventory" if service == "refresh_inventory" else service
        current = reports.get(key, {})
        if key not in reports or (
            current.get("available")
            and index[key][0][0] > index["run_voice_ready_check"][0][0]
        ):
            continue
        # A recorded session failure is itself valid evidence. Do not mask
        # it with the workflow status or keep a previous successful session.
        if (key == "check_alexa_session" and row.get("failure_kind") == "report_error"
                and current.get("observation", {}).get("ok") is False):
            continue
        reports[key] = {
            "available": False, "reason": row["status"], "history": current.get("history", []),
            "generated_at": row.get("finished_at") or workflow.get("generated_at"),
        }
    return {"summary": summary, "reports": reports}


def _latest_report(report_dir: Path, prefix: str) -> Path | None:
    return max(report_dir.glob(f"{prefix}_*.json"), key=_report_mtime, default=None)


_INVENTORY_FIELDS = {
    "endpoints": ("name", "endpoint_name", "legacy_name", "entity_id", "manufacturer", "endpoint_id_masked"),
    "groups": ("name", "group_id_masked", "member_count"),
    "members": ("member_id_masked", "group_id_masked"),
}


def _inventory_slice(report: dict[str, Any], start: int) -> dict[str, list[dict[str, Any]]]:
    """Use one field allowlist for the initial view and every compact page."""
    result = {}
    for section, fields in _INVENTORY_FIELDS.items():
        rows = report.get(section)
        items = result[section] = []
        if not isinstance(rows, list):
            continue
        for row in rows[start:start + MAX_PANEL_ROWS]:
            if not isinstance(row, dict):
                items.append({})
                continue
            item = {key: row.get(key) for key in fields}
            if section == "groups":
                if type(row.get("child_group_count")) is int:
                    item["child_group_count"] = row["child_group_count"]
                children = row.get("child_group_ids_masked")
                if isinstance(children, list):
                    item["child_group_ids_masked"] = [
                        value for value in children[:MAX_PANEL_ROWS]
                        if isinstance(value, str) and re.fullmatch(r"sha1:[0-9a-f]{12}", value)
                    ]
                    if len(item["child_group_ids_masked"]) != len(children):
                        item["children_incomplete"] = True
            else:
                keys = ("display_categories", "appliance_types", "capabilities") if section == "endpoints" else ("display_categories",)
                for key in keys:
                    if isinstance(row.get(key), list):
                        item[key] = [v for v in row[key][:MAX_PANEL_ROWS] if isinstance(v, str)]
                if section == "members" and ("member_name" in row or "display_categories" in row):
                    item["member_name"] = row.get("member_name") if isinstance(row.get("member_name"), str) else None
                    item["voice_enabled"] = "ALEXA_VOICE_ENABLED" in item.get("display_categories", ())
            items.append(item)
    return result


def _add_ha_context(hass: HomeAssistant, data: dict[str, Any]) -> None:
    """Read HA's live registries on its event loop. Never match by a friendly name."""
    # The integration imports the panel during startup. Use its audit rules
    # here after setup, including entity overrides and configured room names.
    from . import _alexa_room_name_for_area, _ha_area_for_entity, _registry_item, _registry_value
    from . import _ha_entity_area_detail, _ha_group_child_entities, _voice_command_matches
    from .const import DEFAULT_VOICE_COMMANDS

    entities = entity_registry.async_get(hass)
    devices = device_registry.async_get(hass)
    areas = area_registry.async_get(hass)
    states = getattr(hass, "states", None)
    floors = None
    for endpoint in data.get("endpoints", ()):
        entity_id = endpoint.get("entity_id")
        # Reuse the report rules for every page, including external devices.
        if "capabilities" in endpoint and (not entity_id or isinstance(entity_id, str)):
            endpoint["voice_commands"] = [
                cmd for cmd in DEFAULT_VOICE_COMMANDS if _voice_command_matches(endpoint, cmd)
            ]
        if not entity_id:
            continue
        if endpoint.get("manufacturer") != "Home Assistant":
            endpoint["ha"] = {"status": "unlinked"}
            continue
        try:
            validate_entity_id_selector(entity_id)
        except ValueError:
            endpoint["ha"] = {"status": "unknown"}
            continue
        entry = _registry_item(entities, "async_get", "entities", entity_id)
        state = states.get(entity_id) if states is not None else None
        area, source = _ha_area_for_entity(entity_id, entities, devices, areas)
        if area:
            area_id, _, _ = _ha_entity_area_detail(entity_id, entities, devices, areas)
            area_entry = _registry_item(areas, "async_get_area", "areas", area_id)
            floor_id = _registry_value(area_entry, "floor_id")
            if floor_id:
                # Optional context only. Never infer a floor from the area's name.
                if floors is None:
                    try:
                        from homeassistant.helpers import floor_registry
                        floors = floor_registry.async_get(hass)
                    except (ImportError, KeyError, AttributeError):
                        floors = False
                floor = _registry_item(floors, "async_get_floor", "floors", floor_id)
                if name := _registry_value(floor, "name"):
                    endpoint["ha_floor"] = name
        if state is not None:
            status = "unavailable" if state.state == "unavailable" else "found"
        elif states is None or entities is None:
            status = "unknown"
        else:
            status = "unavailable" if entry is not None else "missing"
        attrs = state.attributes if state is not None else {}
        endpoint["ha_id_masked"] = stable_mask(entity_id)
        if states is not None:
            children = _ha_group_child_entities(hass, entity_id, entity_registry=entities)
            if children:
                # The children need not themselves be exposed to Alexa.
                endpoint["ha_children_masked"] = [stable_mask(key) for key in sorted(children)[:MAX_PANEL_ROWS]]
                if len(children) > MAX_PANEL_ROWS:
                    endpoint["ha_children_incomplete"] = True
        endpoint["ha"] = {
            "status": status, "domain": entity_id.split(".", 1)[0],
            "name": attrs.get("friendly_name") or _registry_value(entry, "name") or _registry_value(entry, "original_name"),
            "device_class": attrs.get("device_class") or _registry_value(entry, "device_class")
            or _registry_value(entry, "original_device_class"),
            "area": area, "area_source": source, "desired_room": _alexa_room_name_for_area(hass, area),
        }


def _inventory_page_query(query: Any) -> tuple[int, str, str]:
    """Reject duplicate or open-ended parameters before touching the report directory."""
    if len(query) != 3 or set(query) != {"inventory_page", "file", "revision"}:
        raise ValueError
    page, file, digest = query["inventory_page"], query["file"], query["revision"]
    if (not all(isinstance(value, str) for value in (page, file, digest))
            or not re.fullmatch(r"0|[1-9][0-9]{0,4}", page)
            or not re.fullmatch(r"inventory_[0-9]{8}_[0-9]{6}(?:_[0-9]{1,9})?\.json", file)
            or not re.fullmatch(r"[a-f0-9]{64}", digest)):
        raise ValueError
    return int(page), file, digest


def _inventory_snapshot(report_dir: Path, file: str) -> tuple[Path, int]:
    """Resolve a unique latest report from disk, never from a caller-supplied path."""
    latest = heapq.nlargest(2, ((_report_mtime(path), path) for path in report_dir.glob("inventory_*.json")))
    if not latest or latest[0][1].name != file:
        raise PanelRejected("inventory_changed")
    stamp, path = latest[0]
    if (path.is_symlink() or not path.is_file() or path.resolve().parent != report_dir.resolve()
            or (len(latest) > 1 and latest[1][0] == stamp)):
        raise PanelRejected("inventory_changed")
    return path, stamp


def _load_inventory_page(report_dir: Path, page: int, file: str, digest: str) -> dict[str, Any]:
    """Check all rows before slicing, so clipped evidence cannot conceal ambiguous targets."""
    path, stamp = _inventory_snapshot(report_dir, file)
    report = _read_json(path)
    if not report or revision(report) != digest:
        raise PanelRejected("inventory_changed")
    workflow = _latest_report(report_dir, SERVICE_RUN_VOICE_READY_CHECK)
    if workflow and workflow.stat().st_mtime_ns >= stamp:
        steps = _read_json(workflow).get("results") or []
        if not isinstance(steps, list) or any(
            isinstance(step, dict) and step.get("service") == SERVICE_REFRESH_INVENTORY
            and step.get("status") != "OK" for step in steps
        ):
            raise PanelRejected("inventory_changed")
    try:
        age = time.time() - datetime.fromisoformat(str(report.get("generated_at"))).timestamp()
    except (ValueError, OverflowError, OSError):
        raise PanelRejected("inventory_expired") from None
    if not -300 <= age <= 86400:
        raise PanelRejected("inventory_expired")
    if (report.get("errors") or report.get("error") or report.get("ok", True) is not True
            or report.get("complete", True) is not True
            or str(report.get("status") or "").lower() not in ("", "ok", "success", "complete")):
        raise PanelRejected("device_inventory_incomplete")
    require_masked_device_inventory(report)
    counts = {section: report["counts"][section] for section in _INVENTORY_FIELDS}
    start = page * MAX_PANEL_ROWS
    if page and start >= max(counts.values()):
        raise PanelRejected("inventory_changed")
    data = _inventory_slice(report, start)
    if _inventory_snapshot(report_dir, file) != (path, stamp):
        raise PanelRejected("inventory_changed")
    return {"file": file, "revision": digest, "page": page, "page_size": MAX_PANEL_ROWS, "counts": counts, "data": data}


_ROLLBACK_SOURCES = (SERVICE_APPLY_REPAIR_PLAN, SERVICE_APPLY_HA_AREA_SUGGESTIONS)


def _recoverable_count(payload: dict) -> int:
    if payload.get("execute") is not True or not isinstance(payload.get("results"), list):
        return 0
    allowed = PANEL_EXECUTE_SERVICES | {"config/entity_registry/update", "config/device_registry/update"}
    return sum(
        1 for row in payload["results"]
        if isinstance(row, dict) and row.get("status") == "EXECUTED" and row.get("ok") is True
        and row.get("section") and isinstance(row.get("rollback_action"), dict)
        and row["rollback_action"].get("service") in allowed and row["rollback_action"].get("data")
    )


def _check_rollback_path(report_dir: Path, data: dict) -> None:
    """Only preview explicit recoverable reports from the displayed history."""
    raw = data.get("report_path")
    if not isinstance(raw, str) or not raw or data.get("plan_path"):
        raise PanelRejected("rollback_report_required")
    for prefix in _ROLLBACK_SOURCES:
        for report in _report_history(report_dir, prefix):
            if (report["path"] == raw and report["recoverable"]
                    and Path(raw).resolve().parent == report_dir.resolve() and not Path(raw).is_symlink()):
                return
    raise PanelRejected("rollback_report_unavailable")


def _report_history(
    report_dir: Path, prefix: str, limit: int = _HISTORY_LIMIT, *,
    snapshot: tuple[list[Path], dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    if snapshot is None:
        reports = heapq.nlargest(limit, report_dir.glob(f"{prefix}_*.json"), key=_report_mtime)
    else:
        reports = snapshot[0][:limit]
    history: list[dict[str, Any]] = []
    for position, path in enumerate(reports):
        if snapshot is not None and position == 0:
            payload = snapshot[1]
        else:
            _report_mtime(path)
            payload = _read_json(path)
        history.append(
            {
                "path": str(path),
                "file": path.name,
                **({"recoverable": _recoverable_count(payload)} if prefix in _ROLLBACK_SOURCES else {}),
                "generated_at": payload.get("generated_at"),
                "counts": payload.get("counts") if isinstance(payload.get("counts"), dict) else {},
                "status_counts": payload.get("status_counts") if isinstance(payload.get("status_counts"), dict) else {},
            }
        )
    return history


def _read_json(path: Path) -> dict[str, Any]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError, RecursionError):
        return {}
    return payload if isinstance(payload, dict) else {}


def _section_is_truncated(value: Any) -> bool:
    """Expose when the panel adapter clips evidence, including nested lists."""
    if isinstance(value, list):
        return len(value) > MAX_PANEL_ROWS or any(_section_is_truncated(item) for item in value)
    if isinstance(value, dict):
        return any(_section_is_truncated(item) for item in value.values())
    return False


def _limit_section(value: Any) -> Any:
    if isinstance(value, list):
        return [_limit_section(item) for item in value[:MAX_PANEL_ROWS]]
    if isinstance(value, dict):
        result = {str(key): _limit_section(item) for key, item in value.items()}
        # Join historic raw selectors to sanitized findings without changing action.data.
        if value.get("service") and isinstance(value.get("data"), dict):
            for key in ("endpoint_id", "group_id"):
                raw = value["data"].get(key)
                if raw:
                    result.setdefault(key + "_masked", stable_mask(raw))
        for name, key in (("source_endpoint", "endpoint_id"), ("source_group", "group_id")):
            source = result.get(name)
            if isinstance(source, dict) and source.get(key):
                source.setdefault(key + "_masked", stable_mask(source[key]))
        return result
    return value


def _clean_action(service: str, data: dict[str, Any], *, execute: bool = False) -> dict[str, Any]:
    # Validate supplied targets before dropping optional empty values. Otherwise
    # a blank/invalid target can become an omitted filter at the API boundary.
    selector_services = (
        SERVICE_RENAME_ENDPOINT, SERVICE_RENAME_GROUP, SERVICE_DELETE_GROUP,
        SERVICE_ADD_ENDPOINT_TO_GROUP, SERVICE_REMOVE_ENDPOINT_FROM_GROUP,
    )
    if service in selector_services:
        for key in ("entity_id", "endpoint_id", "name", "group_id", "group_name"):
            if key in data and data[key] is not None:
                validator = validate_entity_id_selector if key == "entity_id" else validate_selector_text
                validator(data[key])
    cleaned = {key: value for key, value in data.items() if key in PANEL_ACTION_FIELDS and value not in ("", None)}
    if service == SERVICE_BUILD_MASTER_FEATURE_CREATE_PLAN:
        for key in ("verified_matter", "ha_state"):
            if key in data:
                if not isinstance(data[key], bool):
                    raise ValueError(f"{key} must be a boolean")
                cleaned[key] = data[key]
        if cleaned.get("verified_matter") and cleaned.get("ha_state"):
            raise ValueError("select one light controller")
    if "state_report_path" in data and service == SERVICE_BUILD_NATIVE_DISPATCH_DRY_RUN:
        cleaned["state_report_path"] = data["state_report_path"]
    if "expected_source_hash" in data and service in (
        SERVICE_APPLY_ALEXA_YAML_PLAN, SERVICE_APPLY_REPAIR_PLAN, SERVICE_APPLY_POLICY,
    ):
        if not isinstance(data["expected_source_hash"], str):
            raise ValueError("expected_source_hash must be a string")
        cleaned["expected_source_hash"] = data["expected_source_hash"]
    if execute and service in PANEL_EXECUTE_SERVICES:
        cleaned["execute"] = True
    elif service in FORCE_DRY_RUN_SERVICES:
        cleaned["execute"] = False
    if service == SERVICE_APPLY_AUTOFIX_PLAN:
        cleaned["include_manual_review"] = bool(cleaned.get("include_manual_review", False))
        cleaned["allow_delete_groups"] = bool(cleaned.get("allow_delete_groups", False))
    return cleaned


def _is_admin_request(request: Any) -> bool:
    """Return True only for an authenticated Home Assistant admin user.

    ``requires_auth = True`` guarantees an authenticated user but not an admin
    one, and the sidebar's ``require_admin`` gates only the sidebar route, not
    these API endpoints. The admin decision must therefore be enforced here.
    """
    try:
        user = request["hass_user"]
    except (TypeError, KeyError):
        return False
    return bool(getattr(user, "is_admin", False) and getattr(user, "is_active", False))


def _require_admin(request: web.Request) -> None:
    """Reject non-admin (and unauthenticated) callers on the API views."""
    if not _is_admin_request(request):
        raise Unauthorized()


class AlexaSurfaceManagerSummaryView(HomeAssistantView):
    """Return the latest AlexaSurfaceManager diagnostic summary."""

    url = "/api/alexa_surface_manager/summary"
    name = "api:alexa_surface_manager:summary"
    requires_auth = True

    async def get(self, request: web.Request) -> web.Response:
        """Handle summary requests."""
        _require_admin(request)
        _active_client(request.app["hass"])
        return self.json(_summary(request.app["hass"]))


class AlexaSurfaceManagerPanelDataView(HomeAssistantView):
    """Return panel data from the latest report files."""

    url = "/api/alexa_surface_manager/panel-data"
    name = "api:alexa_surface_manager:panel_data"
    requires_auth = True

    async def get(self, request: web.Request) -> web.Response:
        """Handle panel-data requests."""
        _require_admin(request)
        hass: HomeAssistant = request.app["hass"]
        client = _active_client(hass)
        query = getattr(request, "query", {})
        runtime = hass.data[DOMAIN]
        if query.get("light_status") == "1":
            bindings = await hass.async_add_executor_job(_read_light_bindings, hass.config.path())
            _require_admin(request)
            _require_same_client(hass, client)
            return self.json(_light_snapshot(hass, bindings))
        if any(key in query for key in ("inventory_page", "file", "revision")):
            try:
                args = _inventory_page_query(query)
            except ValueError:
                return self.json({"ok": False, "error": "inventory_page_invalid"}, status_code=400)
            if runtime.get(LAST_INVENTORY_FAILED):
                return self.json({"ok": False, "error": "inventory_changed"}, status_code=409)
            try:
                data = await _async_report_job(hass, _load_inventory_page, *args)
            except (OSError, PanelRejected, ServiceValidationError, UnicodeError) as err:
                reason = str(err) if isinstance(err, PanelRejected) else "inventory_changed"
                return self.json({"ok": False, "error": reason}, status_code=409)
            _require_admin(request)
            _require_same_client(hass, client)
            if runtime.get(LAST_INVENTORY_FAILED):
                return self.json({"ok": False, "error": "inventory_changed"}, status_code=409)
            _add_ha_context(hass, data["data"])
            return self.json(data)
        observations = {
            SERVICE_CHECK_ALEXA_SESSION: runtime.get("last_check_alexa_session"),
            INVENTORY_REPORT_PREFIX: runtime.get("last_inventory"),
        }
        try:
            data = await _async_report_job(hass, _load_panel_data, _summary(hass), observations)
        except (OSError, ServiceValidationError):
            return self.json({"ok": False, "error": "reports_unavailable"}, status_code=409)
        bindings = await hass.async_add_executor_job(_read_light_bindings, hass.config.path())
        _require_admin(request)
        _require_same_client(hass, client)
        data["light_status"] = _light_snapshot(hass, bindings)
        if runtime.get(LAST_INVENTORY_FAILED):
            old = data["reports"][INVENTORY_REPORT_PREFIX]
            if old.get("reason") != "ERROR":
                data["reports"][INVENTORY_REPORT_PREFIX] = {
                    "available": False, "reason": "ERROR", "history": old.get("history", []),
                }
        inventory = data["reports"][INVENTORY_REPORT_PREFIX]
        if inventory["available"]:
            _add_ha_context(hass, inventory["data"])
        session = data["reports"][SERVICE_CHECK_ALEXA_SESSION]
        from . import _ACTIVE_ENTRY

        linked = bool(getattr(client, "has_amazon_auth", False))
        data["light_candidates"] = _light_candidates(hass)
        data["setup"] = {
            "amazon": "linked" if linked else "missing",
            "account_selected": linked,  # Legacy selectors cannot authorize ASM.
            "has_config_entry": runtime.get(_ACTIVE_ENTRY) is not None,
            "session": session.get("session_state", "unknown"), "session_at": session.get("generated_at"),
            "session_current": session.get("from_runtime", False),
            "inventory_current": inventory.get("from_runtime", False),
        }
        return self.json(data)


# Only sections from which buildPlanRows actually constructs cloud proposals.
_PLAN_SECTIONS = {
    SERVICE_BUILD_ROOM_SYNC_PLAN: None,
    SERVICE_BUILD_AUTOFIX_PLAN: None,
    SERVICE_BUILD_RENAME_ADVISOR: ("endpoint_rows", "group_rows"),
    SERVICE_AUDIT_COMPLEX_DEVICES: "duplicate_logical_devices",
    SERVICE_BUILD_ROOM_MEMBERSHIP_EDITOR: "rows",
    SERVICE_BUILD_ROOM_ASSIGNMENT_EDITOR: "rows",
    SERVICE_BUILD_HOMELESS_TRIAGE: "rows",
    SERVICE_BUILD_VOICE_COMMAND_REPORT: "rows",
    SERVICE_BUILD_SEMANTIC_DEVICE_MODEL: "suggested_actions",
}


def _plan_actions(report: dict, section: str | tuple[str, ...] | None):
    """Include blocked duplicates when checking uniqueness."""
    if isinstance(section, tuple):
        for field in section:
            yield from _plan_actions(report, field)
    elif section is None:
        for bucket in ("safe_actions", "manual_review_actions", "blocked_actions"):
            for action in report.get(bucket) or []:
                yield action, bucket == "blocked_actions", {}
    elif section == "suggested_actions":
        for action in report.get(section) or []:
            yield action, False, {}
    else:
        for row in report.get(section) or []:
            if isinstance(row, dict):
                for action in row.get("suggested_actions") or []:
                    yield action, bool(row.get("blocked_reason") or row.get("blocked")
                                       or row.get("execute_allowed") is False
                                       or row.get("risk_level") == "blocked"
                                       or str(row.get("status", "")).lower() in ("blocked", "revoked", "disabled")), row


def _check_plan(report_dir: Path, key: dict, service: str, data: dict) -> tuple[str, dict | None]:
    """Resolve the latest plan on disk. A request never supplies a path."""
    prefix = key.get("report_key")
    if not isinstance(prefix, str) or prefix not in _PLAN_SECTIONS:
        raise PanelRejected("plan_required")
    paths = heapq.nlargest(2, report_dir.glob(f"{prefix}_*.json"), key=_report_mtime)
    if not paths or paths[0].name != key.get("file"):
        raise PanelRejected("plan_changed")
    if len(paths) > 1 and paths[0].stat().st_mtime_ns == paths[1].stat().st_mtime_ns:
        raise PanelRejected("plan_ambiguous")
    report = _read_json(paths[0])
    if revision(report) != key.get("revision") or report.get("errors") or report.get("error"):
        raise PanelRejected("plan_changed")
    if (str(report.get("status") or "").lower() not in ("", "ok", "success", "ready", "complete")
            or report.get("complete") is False or report.get("ok") is False):
        raise PanelRejected("plan_unavailable")
    try:
        age = time.time() - datetime.fromisoformat(str(report.get("generated_at"))).timestamp()
    except (ValueError, OverflowError, OSError):
        raise PanelRejected("plan_undated") from None
    if not -300 <= age <= 86400:
        raise PanelRejected("plan_expired")
    workflow = _latest_report(report_dir, SERVICE_RUN_VOICE_READY_CHECK)
    if workflow and workflow.stat().st_mtime_ns >= paths[0].stat().st_mtime_ns:
        for step in _read_json(workflow).get("results") or ():
            if isinstance(step, dict) and step.get("service") == prefix and step.get("status") != "OK":
                raise PanelRejected("plan_unavailable")
    audit = _latest_report(report_dir, SERVICE_AUDIT_ALEXA_TO_HA)
    if audit and audit.stat().st_mtime_ns > paths[0].stat().st_mtime_ns:
        raise PanelRejected("audit_changed")
    if prefix == SERVICE_BUILD_AUTOFIX_PLAN:
        repair = _latest_report(report_dir, SERVICE_BUILD_REPAIR_PLAN)
        if repair is None or str(repair) != report.get("repair_plan_path"):
            raise PanelRejected("source_plan_changed")
    matches = []
    for action, blocked, row in _plan_actions(report, _PLAN_SECTIONS[prefix]):
        if not isinstance(action, dict) or action.get("service") != service:
            continue
        proposal = action.get("data")
        if not isinstance(proposal, dict):
            continue
        try:
            candidate = _clean_action(service, proposal)
        except ValueError:
            continue
        if revision(candidate) == revision(data):
            veto = (blocked or action.get("blocked_reason") or action.get("blocked")
                    or action.get("risk_level") == "blocked" or action.get("execute_allowed") is False
                    or str(action.get("status", "")).lower() in ("blocked", "revoked", "disabled"))
            matches.append((veto, row))
    if len(matches) != 1 or matches[0][0] or data.get("allow_multiple") or data.get("output_dir"):
        raise PanelRejected("proposal_missing_ambiguous_or_blocked")
    source = matches[0][1]
    if "device_change" in source:
        change = source["device_change"]
        validate_device_change(prefix, change)
        section = "endpoint_rows" if prefix == SERVICE_BUILD_RENAME_ADVISOR else "rows"
        if not any(source is row for row in report.get(section) or []):
            raise PanelRejected("device_selection_changed")
        allowed = {
            "rename": (SERVICE_RENAME_ENDPOINT,),
            "add": (SERVICE_ADD_ENDPOINT_TO_GROUP,),
            "move": (SERVICE_ADD_ENDPOINT_TO_GROUP, SERVICE_REMOVE_ENDPOINT_FROM_GROUP),
            "remove": (SERVICE_REMOVE_ENDPOINT_FROM_GROUP,),
        }
        if service not in allowed[change["operation"]]:
            raise PanelRejected("device_selection_changed")
        return "", change
    if prefix == SERVICE_BUILD_RENAME_ADVISOR and service == SERVICE_RENAME_GROUP:
        if not isinstance(source.get("group"), dict) or not any(
            source is row for row in report.get("group_rows") or []
        ):
            raise PanelRejected("group_selection_changed")
        group = source["group"]
        mask = group.get("group_id_masked")
        if (not isinstance(mask, str) or not mask or not group.get("name")
                or not group["name"] == data.get("group_name") == data.get("expected_current_name")
                or set(data) != {"execute", "group_name", "expected_current_name", "new_name"}):
            raise PanelRejected("group_selection_changed")
        return mask, None
    return "", None


def _validate_plan_input(service: str, data: dict[str, Any]) -> None:
    """Keep the panel from silently selecting all rules or creating an empty light plan."""
    if service == SERVICE_BUILD_MASTER_FEATURE_CREATE_PLAN:
        ids = []
        for field in ("master_entity", "power_entity", "feature_entity"):
            try:
                entity = validate_entity_id_selector(data.get(field))
            except ValueError:
                raise PanelRejected("light_plan_entities_required") from None
            domains = ("light", "switch") if field == "power_entity" else ("light",)
            if entity.split(".", 1)[0] not in domains:
                raise PanelRejected("light_plan_invalid_domain")
            ids.append(entity)
        if len(set(ids)) != 3:
            raise PanelRejected("light_plan_distinct_entities_required")
    elif service == SERVICE_BUILD_APPROVED_YAML_PLAN:
        actions = data.get("actions")
        if not isinstance(actions, list) or not actions or any(not isinstance(row, dict) for row in actions):
            raise PanelRejected("yaml_selection_required")
    elif service == SERVICE_BUILD_APPROVED_POLICY_PLAN:
        entries = data.get("entries")
        if not isinstance(entries, list) or not entries:
            raise PanelRejected("policy_selection_required")
        for row in entries:
            if not isinstance(row, dict):
                raise PanelRejected("invalid_policy_selection")
            key = row.get("canonical_key") or row.get("key")
            value = row.get("value")
            if not isinstance(key, str) or key not in POLICY_KEY_META or not isinstance(value, str) or not value.strip():
                raise PanelRejected("invalid_policy_selection")


async def _dispatch_panel(hass, request, payload, service, data, execute):
    """A panel write consumes one user-, plan-, client- and target-bound preview."""
    client = _active_client(hass)
    _validate_plan_input(service, data)
    if service == SERVICE_ROLLBACK_APPLY_REPORT:
        await _async_report_job(hass, _check_rollback_path, data)
    key = payload.get("plan_key")
    account = expected = binding = ""
    group_mask = ""
    change = payload.get("device_change")
    if "device_change" in payload:
        if set(payload) != {"service", "data", "device_change"} or payload["data"] != {}:
            raise PanelRejected("device_change_invalid")
        validate_device_change(service, change)
    proposal = payload.get("group_rename")
    if proposal is not None:
        if (service != SERVICE_BUILD_RENAME_ADVISOR or key is not None or execute or data
                or not isinstance(proposal, dict) or set(proposal) != {"name", "group_id_masked", "new_name"}):
            raise PanelRejected("invalid_group_rename")
        try:
            validate_selector_text(proposal["group_id_masked"])
            validate_group_rename(proposal["name"], proposal["new_name"])
        except ValueError:
            raise PanelRejected("invalid_group_rename") from None
    if execute or key is not None:
        user_id = getattr(request["hass_user"], "id", None)
        if service not in PANEL_EXECUTE_SERVICES or not isinstance(key, dict) or not user_id:
            raise PanelRejected("plan_required")
        store = hass.data[DOMAIN].setdefault("_panel_previews", {})
        now = time.monotonic()
        for token, (deadline, _, _) in list(store.items()):
            if deadline <= now:
                store.pop(token)
        ticket = store.pop(str(payload.get("preview_token") or ""), None) if execute else None
        if execute and not ticket:
            raise PanelRejected("preview_required")
        # Consume equivalent tickets before yielding. The target fingerprint
        # includes the operation, so a move keeps its separate removal ticket.
        if ticket:
            for other, (_, binding_id, target) in list(store.items()):
                if target == ticket[2] and binding_id == ticket[1]:
                    store.pop(other)
        account = await client.async_account_identity()
        _require_same_client(hass, client)
        if not account:
            raise PanelRejected("account_required")
        dry_data = {**data, "execute": False}
        binding = revision([user_id, account, key, service, dry_data])
        if ticket:
            if ticket[1] != binding:
                raise PanelRejected("preview_changed")
            expected = ticket[2]
        group_mask, change = await _async_report_job(hass, _check_plan, key, service, dry_data)
        if not _is_admin_request(request) or (ticket and ticket[0] <= time.monotonic()):
            raise PanelRejected("preview_expired")
    _require_same_client(hass, client)
    prefix = INVENTORY_REPORT_PREFIX if service == SERVICE_REFRESH_INVENTORY else service
    with capture_panel_report(prefix, account, expected) as evidence:
        evidence.rename_request = proposal
        evidence.expected_group_mask = group_mask
        evidence.device_change = change
        await hass.services.async_call(DOMAIN, service, data, blocking=True)
    if execute and evidence.report:
        for row in evidence.report.get("rows") or []:
            if isinstance(row, dict) and (
                row.get("status") in (401, 403) or _graphql_errors_indicate_auth(row.get("errors"))
            ):
                raise PanelRejected("alexa_session_expired")
    result = {
        "ok": True, "service": service, "data": data, "execute": execute,
        "report_file": evidence.file,
        "report_revision": revision(evidence.report) if evidence.file else "",
    }
    if account and not execute and evidence.valid_preview():
        if hass.data.get(DOMAIN, {}).get(DATA_CLIENT) is not client or await client.async_account_identity() != account:
            raise PanelRejected("account_changed")
        _require_same_client(hass, client)
        while len(store) >= 256:
            store.pop(next(iter(store)))
        token = secrets.token_urlsafe(32)
        store[token] = (time.monotonic() + 300, binding, evidence.target)
        result["preview_token"] = token
    return result


class AlexaSurfaceManagerPanelActionView(HomeAssistantView):
    """Run a limited set of panel actions."""

    url = "/api/alexa_surface_manager/action"
    name = "api:alexa_surface_manager:action"
    requires_auth = True

    async def post(self, request: web.Request) -> web.Response:
        """Handle panel action requests."""
        _require_admin(request)
        hass: HomeAssistant = request.app["hass"]
        client = _active_client(hass)
        try:
            payload = await request.json()
        except json.JSONDecodeError:
            return self.json({"ok": False, "error": "invalid_json"}, status_code=400)
        _require_same_client(hass, client)
        if not isinstance(payload, dict) or not isinstance(payload.get("execute", False), bool):
            return self.json({"ok": False, "error": "invalid_payload"}, status_code=400)
        service = str(payload.get("service") or "")
        if service not in PANEL_ACTION_SERVICES:
            return self.json({"ok": False, "error": "service_not_allowed"}, status_code=400)
        execute_requested = bool(payload.get("execute", False))
        if execute_requested and service not in PANEL_EXECUTE_SERVICES:
            return self.json({"ok": False, "error": "service_not_executable_from_panel"}, status_code=400)
        if execute_requested and str(payload.get("confirm_execute") or "") != PANEL_EXECUTE_CONFIRMATION:
            return self.json({"ok": False, "error": "execute_confirmation_required"}, status_code=400)
        raw_data = payload.get("data") if isinstance(payload.get("data"), dict) else {}
        try:
            data = _clean_action(service, raw_data, execute=execute_requested)
        except ValueError:
            return self.json({"ok": False, "error": "invalid_selector"}, status_code=400)
        try:
            result = await _dispatch_panel(hass, request, payload, service, data, execute_requested)
        except PanelRejected as err:
            return self.json({"ok": False, "error": str(err)}, status_code=409)
        except ServiceValidationError as err:
            if session_unavailable(err):
                return self.json({"ok": False, "error": "alexa_session_expired"}, status_code=400)
            status = 409 if str(err) == "write_in_progress" else 400
            return self.json({"ok": False, "error": str(err)}, status_code=status)
        except Exception as err:
            if service in PANEL_EXECUTE_SERVICES and isinstance(err, (HomeAssistantError, OSError)):
                code = "alexa_session_expired" if session_unavailable(err) else "action_unverified"
                return self.json({"ok": False, "error": code}, status_code=502)
            if service != SERVICE_REFRESH_INVENTORY or not hass.data.get(DOMAIN, {}).get(LAST_INVENTORY_FAILED):
                raise
            _require_same_client(hass, client)
            return self.json({"ok": False, "error": "inventory_read_failed"}, status_code=502)
        return self.json(result)


class AlexaSurfaceManagerPanelView(HomeAssistantView):
    """Return the AlexaSurfaceManager diagnostic panel."""

    url = "/api/alexa_surface_manager/panel"
    name = "api:alexa_surface_manager:panel"
    # The sidebar loads this static shell before making authenticated requests.
    # Keep all installation data behind the separate admin views.
    requires_auth = False

    async def get(self, request: web.Request) -> web.Response:
        """Handle panel requests."""
        _active_client(request.app["hass"])
        return web.Response(text=PANEL_HTML, content_type="text/html", headers={"Cache-Control": "no-store"})


class AlexaSurfaceManagerPanelModuleView(HomeAssistantView):
    """Serve only the static sidebar element. It contains no session or data."""

    url = "/api/alexa_surface_manager/panel.js"
    name = "api:alexa_surface_manager:panel_module"
    requires_auth = False

    async def get(self, request: web.Request) -> web.Response:
        """Serve the browser module only while the integration is active."""
        _active_client(request.app["hass"])
        return web.Response(text=PANEL_MODULE, content_type="text/javascript", headers={"Cache-Control": "no-store"})


from .panel_js import PANEL_MODULE  # noqa: E402
from .panel_template import PANEL_HTML  # noqa: E402  (large HTML split out, N4e)
