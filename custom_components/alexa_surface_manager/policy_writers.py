"""AlexaSurfaceManager policy writers (M4D extraction).

Writes only
alexa_surface_manager/ignore.yaml and alexa_surface_manager/semantic_devices.yaml via the atomic
helper, keeping the C3 confirm gate and C5 containment. No hass/client/Alexa,
no alexa.yaml, no source_hash, no rollback.
"""

from __future__ import annotations

from datetime import datetime
import difflib
import json
from pathlib import Path
from typing import Any

import yaml

from homeassistant.exceptions import HomeAssistantError

from .const import SERVICE_APPLY_POLICY, SERVICE_APPLY_SEMANTIC_POLICY
from .policy_paths import fixed_policy_path
from .semantic_model import semantic_models_from_policy_payload, semantic_policy_shape_errors
from .write_helpers import _atomic_write_text, _backup_before_write, _read_original


def _ignore_policy_path(config_path: Path, raw_path: Any = None) -> Path:
    return fixed_policy_path(config_path, raw_path, "ignore.yaml")


_POLICY_KEY_META = {
    "homeless_entities": ("homeless_entities", "entity_id"),
    "ignored_entities": ("homeless_entities", "entity_id"),
    "homeless_names": ("homeless_names", "name"),
    "ignored_names": ("homeless_names", "name"),
    "homeless_domains": ("homeless_domains", "domain"),
    "ignored_domains": ("homeless_domains", "domain"),
    "homeless_manufacturers": ("homeless_manufacturers", "manufacturer"),
    "ignored_manufacturers": ("homeless_manufacturers", "manufacturer"),
    "allowed_external_room_names": ("allowed_external_room_names", "name"),
    "external_room_allowed_names": ("allowed_external_room_names", "name"),
    "allowed_external_room_manufacturers": ("allowed_external_room_manufacturers", "manufacturer"),
    "external_room_allowed_manufacturers": ("allowed_external_room_manufacturers", "manufacturer"),
    "allowed_external_room_categories": ("allowed_external_room_categories", "category"),
    "external_room_allowed_categories": ("allowed_external_room_categories", "category"),
    "allowed_external_room_capabilities": ("allowed_external_room_capabilities", "capability"),
    "external_room_allowed_capabilities": ("allowed_external_room_capabilities", "capability"),
    "review_external_room_names": ("review_external_room_names", "name"),
    "external_room_review_names": ("review_external_room_names", "name"),
    "review_external_room_manufacturers": ("review_external_room_manufacturers", "manufacturer"),
    "external_room_review_manufacturers": ("review_external_room_manufacturers", "manufacturer"),
    "review_external_room_categories": ("review_external_room_categories", "category"),
    "external_room_review_categories": ("review_external_room_categories", "category"),
    "review_external_room_capabilities": ("review_external_room_capabilities", "capability"),
    "external_room_review_capabilities": ("review_external_room_capabilities", "capability"),
}


def _policy_values_for_validation(raw: Any) -> tuple[list[str], list[dict[str, Any]], list[dict[str, Any]]]:
    warnings: list[dict[str, Any]] = []
    invalid: list[dict[str, Any]] = []
    if raw is None:
        return [], warnings, invalid
    if isinstance(raw, str):
        warnings.append({"status": "scalar_string_accepted", "message": "Prefer a YAML list for policy values"})
        values = [raw]
    elif isinstance(raw, list):
        values = raw
    else:
        invalid.append(
            {
                "status": "invalid_type",
                "expected": "string_or_list_of_strings",
                "actual": type(raw).__name__,
            }
        )
        return [], warnings, invalid

    normalized: list[str] = []
    for index, item in enumerate(values):
        if not isinstance(item, str):
            invalid.append(
                {
                    "status": "invalid_item_type",
                    "index": index,
                    "expected": "string",
                    "actual": type(item).__name__,
                }
            )
            continue
        value = item.strip()
        if not value:
            invalid.append({"status": "blank_value", "index": index})
            continue
        normalized.append(value)
    return normalized, warnings, invalid


def _render_input(render_report: dict[str, Any]) -> tuple[str, list[dict[str, Any]]]:
    """A failed render can still contain a syntactically valid, partial mapping."""
    text = render_report.get("rendered_yaml")
    counts = render_report.get("counts", {})
    errors = []
    if (render_report.get("ok", True) is not True
            or not isinstance(counts, dict)
            or any(counts.get(key) for key in ("errors", "blocked", "read_errors", "invalid_values", "unknown_keys"))
            or any(render_report.get(key) for key in ("errors", "read_errors", "invalid_values", "unknown_keys"))):
        errors.append({"status": "incomplete_render", "message": "Correct the source errors and render the policy again."})
    return text if isinstance(text, str) else "", errors


def _apply_semantic_policy_report(
    render_report: dict[str, Any],
    config_path: Path,
    raw_policy_path: Any,
    *,
    execute: bool,
    confirm: bool,
) -> dict[str, Any]:
    rendered_yaml, errors = _render_input(render_report)
    if not rendered_yaml.strip():
        errors.append({"status": "missing_rendered_yaml", "message": "render_semantic_policy report has no rendered_yaml"})
    else:
        try:
            payload = yaml.safe_load(rendered_yaml)
        except yaml.YAMLError as err:
            errors.append({"status": "yaml_error", "message": str(err)})
            payload = {}
        if (not isinstance(payload, dict) or set(payload) != {"semantic_devices"}
                or not isinstance(payload["semantic_devices"], dict)):
            errors.append({"status": "invalid_rendered_yaml", "message": "Expected a semantic_devices mapping."})
        else:
            errors.extend(semantic_policy_shape_errors(payload))
            models, invalid = semantic_models_from_policy_payload(payload, source_path="rendered policy")
            if invalid:
                errors.append({"status": "invalid_entry", "message": "Check the master lights and their platforms."})
            if len({model["master_entity"] for model in models}) != len(models):
                errors.append({"status": "duplicate_master_entity", "message": "Declare each master light once."})

    policy_path = fixed_policy_path(config_path, raw_policy_path, "semantic_devices.yaml")
    original_bytes, original_text = _read_original(policy_path) if policy_path.exists() else (None, "")
    updated_text = rendered_yaml if rendered_yaml.endswith("\n") else rendered_yaml + "\n"
    changed = updated_text != original_text
    diff = list(
        difflib.unified_diff(
            original_text.splitlines(),
            updated_text.splitlines(),
            fromfile=str(policy_path),
            tofile=f"{policy_path} (planned)",
            lineterm="",
        )
    )
    backup_path = None
    status = "DRY_RUN"
    result = {
        "service": SERVICE_APPLY_SEMANTIC_POLICY,
        "target_path": str(policy_path),
        "status": "DRY_RUN",
        "changed": changed,
    }
    if errors:
        status = "BLOCKED"
        result["status"] = "BLOCKED"
        result["reason"] = "invalid_rendered_policy"
    elif execute and not confirm:
        status = "BLOCKED"
        result["status"] = "BLOCKED"
        result["reason"] = "execute_requires_confirm_true"
    elif execute and confirm:
        status = "EXECUTED" if changed else "NO_CHANGE"
        if changed:
            policy_path.parent.mkdir(parents=True, exist_ok=True)
            fixed_policy_path(config_path, raw_policy_path, policy_path.name)
            backup_path = _backup_before_write(policy_path, original_bytes)
            _atomic_write_text(policy_path, updated_text)
        result["status"] = status

    counts = {
        "results": 1,
        "applied": 1 if status == "EXECUTED" else 0,
        "blocked": 1 if status == "BLOCKED" else 0,
        "changed": 1 if changed else 0,
        "errors": len(errors),
    }
    return {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "execute": execute,
        "confirm": confirm,
        "status": status,
        "render_report_path": render_report.get("path"),
        "semantic_policy_path": str(policy_path),
        "backup_path": backup_path,
        "changed": changed,
        "counts": counts,
        "errors": errors,
        "results": [result],
        "unified_diff": diff,
    }


def _apply_ignore_policy_report(
    render_report: dict[str, Any],
    config_path: Path,
    raw_policy_path: Any,
    *,
    execute: bool,
    confirm: bool,
) -> dict[str, Any]:
    rendered_yaml, errors = _render_input(render_report)
    if not rendered_yaml.strip():
        errors.append({"status": "missing_rendered_yaml", "message": "render_policy report has no rendered_yaml"})
    else:
        try:
            parsed = yaml.safe_load(rendered_yaml)
        except yaml.YAMLError as err:
            errors.append({"status": "yaml_error", "message": str(err)})
            parsed = {}
        if not isinstance(parsed, dict):
            errors.append({"status": "invalid_rendered_yaml", "message": "rendered_yaml must contain a mapping"})
        else:
            for key in sorted(str(item) for item in parsed):
                if key not in _POLICY_KEY_META or _POLICY_KEY_META[key][0] != key:
                    errors.append({"status": "invalid_policy_key", "key": key})
                    continue
                _values, _warnings, invalid = _policy_values_for_validation(parsed.get(key))
                for row in invalid:
                    errors.append({"key": key, **row})

    policy_path = _ignore_policy_path(config_path, raw_policy_path)
    original_bytes, original_text = _read_original(policy_path) if policy_path.exists() else (None, "")
    updated_text = rendered_yaml if rendered_yaml.endswith("\n") else rendered_yaml + "\n"
    changed = updated_text != original_text
    diff = list(
        difflib.unified_diff(
            original_text.splitlines(),
            updated_text.splitlines(),
            fromfile=str(policy_path),
            tofile=f"{policy_path} (planned)",
            lineterm="",
        )
    )
    backup_path = None
    status = "DRY_RUN"
    result = {
        "service": SERVICE_APPLY_POLICY,
        "target_path": str(policy_path),
        "status": "DRY_RUN",
        "changed": changed,
    }
    if errors:
        status = "BLOCKED"
        result["status"] = "BLOCKED"
        result["reason"] = "invalid_rendered_policy"
    elif execute and not confirm:
        status = "BLOCKED"
        result["status"] = "BLOCKED"
        result["reason"] = "execute_requires_confirm_true"
    elif execute and confirm:
        status = "EXECUTED" if changed else "NO_CHANGE"
        if changed:
            policy_path.parent.mkdir(parents=True, exist_ok=True)
            fixed_policy_path(config_path, raw_policy_path, policy_path.name)
            backup_path = _backup_before_write(policy_path, original_bytes)
            _atomic_write_text(policy_path, updated_text)
        result["status"] = status

    counts = {
        "results": 1,
        "applied": 1 if status == "EXECUTED" else 0,
        "blocked": 1 if status == "BLOCKED" else 0,
        "changed": 1 if changed else 0,
        "errors": len(errors),
    }
    return {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "execute": execute,
        "confirm": confirm,
        "status": status,
        "render_report_path": render_report.get("path"),
        "ignore_path": str(policy_path),
        "backup_path": backup_path,
        "changed": changed,
        "counts": counts,
        "errors": errors,
        "results": [result],
        "unified_diff": diff,
    }
