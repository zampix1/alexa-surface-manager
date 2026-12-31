"""Ignore-policy read-only service handlers (S6-A extraction).

Module-level handlers extracted from ``_async_register_services``. Init-local
dependencies are injected via ``PolicyHandlerContext`` and bound at
registration with ``functools.partial``; this module never imports
``__init__``.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any, Callable

from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.exceptions import HomeAssistantError

from .policy_render import render_ignore_policy_report as render_ignore_policy_payload
from .report_helpers import ServiceValidationError, _latest_report_paths, _read_json_path
from .const import (
    CONF_IGNORE_PATH,
    DOMAIN,
    EVENT_REPORT,
    SERVICE_BUILD_APPROVED_POLICY_PLAN,
    SERVICE_BUILD_HOMELESS_TRIAGE,
    SERVICE_BUILD_POLICY_EDITOR,
    SERVICE_RENDER_POLICY,
    SERVICE_VALIDATE_POLICY,
)


@dataclass(frozen=True)
class PolicyHandlerContext:
    """Dependencies required by the ignore-policy read-only cluster."""

    get_client: Callable[[HomeAssistant], Any]
    output_dir: Callable[[HomeAssistant, ServiceCall], str]
    report_path_from_raw: Callable[[Any, Any], Any]
    report_path_from_call: Callable[[Any, ServiceCall, str], Any]
    read_ignore_policy_for_validation: Callable[..., tuple[Any, Any]]
    validate_ignore_policy_report: Callable[..., dict[str, Any]]
    policy_editor_report: Callable[..., dict[str, Any]]
    build_approved_policy_plan_report: Callable[..., dict[str, Any]]


async def validate_policy(hass: HomeAssistant, ctx: PolicyHandlerContext, call: ServiceCall) -> None:
    client = ctx.get_client(hass)
    inventory = await client.async_fetch_inventory()
    policy, read_errors = await hass.async_add_executor_job(
        ctx.read_ignore_policy_for_validation,
        client.config_path,
        call.data.get(CONF_IGNORE_PATH),
    )
    report = {
        "generated_at": inventory["generated_at"],
        **ctx.validate_ignore_policy_report(inventory, policy, read_errors),
    }
    path = await client.async_write_report(SERVICE_VALIDATE_POLICY, report, ctx.output_dir(hass, call))
    hass.data[DOMAIN]["last_policy_validation"] = report
    hass.bus.async_fire(
        EVENT_REPORT,
        {"service": SERVICE_VALIDATE_POLICY, "path": path, "counts": report["counts"]},
    )


def _read_policy_and_triage(
    ctx: PolicyHandlerContext, client: Any, call: ServiceCall, output_dir: str
) -> tuple[dict[str, Any], list[dict[str, Any]], str, dict[str, Any], list[dict[str, Any]]]:
    """Resolve and load both the policy and optional triage source in one worker."""
    policy, errors = ctx.read_ignore_policy_for_validation(client.config_path, call.data.get(CONF_IGNORE_PATH))
    if not call.data.get("include_suggestions", True):
        return policy, errors, "", {}, []
    source = ""
    try:
        raw = call.data.get("triage_report_path")
        if raw:
            path = ctx.report_path_from_raw(client, raw)
        else:
            matches = _latest_report_paths(client.config_path.resolve(), output_dir, SERVICE_BUILD_HOMELESS_TRIAGE, 1)
            if not matches:
                return policy, errors, "", {}, [{
                    "status": "missing_homeless_triage_report",
                    "message": "Run build_homeless_triage to include suggested ignore entries.",
                }]
            path = matches[0]
        source = str(path)
        return policy, errors, source, _read_json_path(path), []
    except HomeAssistantError as err:
        # Keep a malformed optional report distinct from a rejected location.
        status = "triage_report_read_error" if source else "triage_report_unavailable"
        warning = {"status": status, "message": str(err)}
    except (OSError, ValueError) as err:
        warning = {"status": "triage_report_read_error", "message": str(err)}
    return policy, errors, source, {}, [warning]


async def build_policy_editor(hass: HomeAssistant, ctx: PolicyHandlerContext, call: ServiceCall) -> None:
    client = ctx.get_client(hass)
    inventory = await client.async_fetch_inventory()
    policy, read_errors, source_triage_path, triage_report, source_warnings = await hass.async_add_executor_job(
        _read_policy_and_triage, ctx, client, call, ctx.output_dir(hass, call)
    )
    report = {
        "generated_at": inventory["generated_at"],
        "source_triage_path": source_triage_path,
        **ctx.policy_editor_report(inventory, policy, read_errors, triage_report),
    }
    if source_warnings:
        report["warnings"] = source_warnings
        report["counts"]["source_warnings"] = len(source_warnings)
    path = await client.async_write_report(SERVICE_BUILD_POLICY_EDITOR, report, ctx.output_dir(hass, call))
    hass.data[DOMAIN]["last_policy_editor"] = report
    hass.bus.async_fire(
        EVENT_REPORT,
        {"service": SERVICE_BUILD_POLICY_EDITOR, "path": path, "counts": report["counts"]},
    )


async def render_policy(hass: HomeAssistant, ctx: PolicyHandlerContext, call: ServiceCall) -> None:
    client = ctx.get_client(hass)
    policy, read_errors, source_triage_path, triage_report, source_warnings = await hass.async_add_executor_job(
        _read_policy_and_triage, ctx, client, call, ctx.output_dir(hass, call)
    )
    suggested_ignore_entries: list[dict[str, Any]] = []
    if source_triage_path and not source_warnings:
        raw_suggestions = triage_report.get("suggested_ignore_entries")
        if isinstance(raw_suggestions, list):
            suggested_ignore_entries = raw_suggestions
        else:
            source_warnings.append(
                {
                    "status": "missing_suggested_ignore_entries",
                    "message": "Homeless triage report does not contain suggested_ignore_entries.",
                }
            )

    report = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        **render_ignore_policy_payload(
            policy,
            suggested_ignore_entries=suggested_ignore_entries,
            source_triage_path=source_triage_path,
            source_warnings=source_warnings,
            read_errors=read_errors,
        ),
    }
    path = await client.async_write_report(SERVICE_RENDER_POLICY, report, ctx.output_dir(hass, call))
    hass.data[DOMAIN]["last_render_policy"] = report
    hass.bus.async_fire(
        EVENT_REPORT,
        {"service": SERVICE_RENDER_POLICY, "path": path, "counts": report["counts"]},
    )


async def build_approved_policy_plan(hass: HomeAssistant, ctx: PolicyHandlerContext, call: ServiceCall) -> None:
    entries = call.data.get("entries")
    if not isinstance(entries, list) or not entries:
        raise ServiceValidationError("Select at least one suggested policy entry.")
    client = ctx.get_client(hass)

    def read_policy_and_selected_entries() -> dict[str, Any]:
        try:
            editor_path = ctx.report_path_from_call(client, call, SERVICE_BUILD_POLICY_EDITOR)
            # Automatic lookup may return a symlink. Apply the same containment
            # check as for an explicit source before reading the file.
            editor_path = ctx.report_path_from_raw(client, editor_path)
            if call.data.get("plan_path") and call.data.get("report_path"):
                if editor_path != ctx.report_path_from_raw(client, call.data["report_path"]):
                    raise ValueError("conflicting policy editor paths")
            editor = _read_json_path(editor_path)
        except (HomeAssistantError, OSError, ValueError) as err:
            raise ServiceValidationError("Select a readable policy editor report.") from err
        if (
            not isinstance(editor, dict)
            or not isinstance(editor.get("suggested_entries"), list)
            or editor.get("errors") or editor.get("error")
            or editor.get("ok") is False or editor.get("complete") is False
            or str(editor.get("status") or "").lower() not in ("", "ok", "success", "ready", "complete")
        ):
            raise ServiceValidationError("The policy editor report is invalid. Rebuild it before selecting entries.")
        policy, read_errors = ctx.read_ignore_policy_for_validation(
            client.config_path,
            call.data.get(CONF_IGNORE_PATH),
        )
        source_policy = editor.get("policy", {})
        if not isinstance(source_policy, dict) or any(
            source_policy[key] != policy.get(key) for key in ("path", "exists") if key in source_policy
        ):
            raise ServiceValidationError("Rebuild the editor for the selected policy file.")
        return {
            "generated_at": datetime.now().isoformat(timespec="seconds"),
            **ctx.build_approved_policy_plan_report(
                policy,
                read_errors,
                entries,
                suggestions=editor["suggested_entries"],
                source_policy_editor_path=str(editor_path),
                approval_note=str(call.data.get("approval_note") or "panel_selected_policy_entries"),
            ),
        }

    report = await hass.async_add_executor_job(read_policy_and_selected_entries)
    path = await client.async_write_report(SERVICE_BUILD_APPROVED_POLICY_PLAN, report, ctx.output_dir(hass, call))
    hass.data[DOMAIN]["last_approved_policy_plan"] = report
    hass.bus.async_fire(
        EVENT_REPORT,
        {"service": SERVICE_BUILD_APPROVED_POLICY_PLAN, "path": path, "counts": report["counts"]},
    )
