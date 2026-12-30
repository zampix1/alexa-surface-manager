"""Inventory/session read-only service handlers (S5-A extraction).

Module-level handlers extracted from ``_async_register_services`` in
``__init__.py``. They take their infrastructure dependencies explicitly
(``get_client``/``get_output_dir``) and are wired via ``functools.partial`` at
registration time. Session failures expose only sanitized categories, never
the original network or provider exception.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Callable

from homeassistant.core import HomeAssistant, ServiceCall

from .client import AlexaCloudClient, public_endpoint, public_group, public_member, session_unavailable
from .const import (
    CONF_OUTPUT_DIR,
    DATA_CLIENT,
    DEFAULT_OUTPUT_DIR,
    DOMAIN,
    EVENT_REPORT,
    SERVICE_CHECK_ALEXA_SESSION,
    SERVICE_REFRESH_INVENTORY,
)

GetClient = Callable[[HomeAssistant], AlexaCloudClient]
GetOutputDir = Callable[[HomeAssistant, ServiceCall], str]
LAST_INVENTORY_FAILED = "last_inventory_failed"


async def refresh_inventory(
    hass: HomeAssistant,
    get_client: GetClient,
    get_output_dir: GetOutputDir,
    call: ServiceCall,
) -> None:
    client = get_client(hass)
    runtime = hass.data[DOMAIN]
    output_dir = get_output_dir(hass, call)
    panel_dir = output_dir == (runtime.get(CONF_OUTPUT_DIR) or DEFAULT_OUTPUT_DIR)
    # A failed read must not turn a previous report into current evidence.
    # Keep only a runtime flag for this account, never the exception or a
    # synthetic inventory file that other services might treat as data.
    try:
        path, public_inventory = await _save_inventory(client, output_dir)
    except Exception:
        if panel_dir and runtime.get(DATA_CLIENT) is client:
            runtime[LAST_INVENTORY_FAILED] = True
        raise
    if runtime.get(DATA_CLIENT) is not client or hass.data.get(DOMAIN) is not runtime:
        return
    if panel_dir:
        runtime.pop(LAST_INVENTORY_FAILED, None)
    runtime["last_inventory"] = public_inventory
    hass.bus.async_fire(
        EVENT_REPORT,
        {"service": SERVICE_REFRESH_INVENTORY, "path": path, "counts": public_inventory["counts"]},
    )


async def _save_inventory(client: AlexaCloudClient, output_dir: str) -> tuple[str, dict[str, Any]]:
    inventory = await client.async_fetch_inventory()
    public_inventory = {
        "generated_at": inventory["generated_at"],
        "query_status": inventory["query_status"],
        "counts": inventory["counts"],
        "endpoints": [public_endpoint(endpoint) for endpoint in inventory["endpoints"]],
        "groups": [public_group(group) for group in inventory["groups"]],
        "members": [public_member(member) for member in inventory["members"]],
    }
    path = await client.async_write_report("inventory", public_inventory, output_dir)
    return path, public_inventory


async def check_alexa_session(
    hass: HomeAssistant,
    get_client: GetClient,
    get_output_dir: GetOutputDir,
    call: ServiceCall,
) -> None:
    client = get_client(hass)
    runtime = hass.data[DOMAIN]
    output_dir = get_output_dir(hass, call)
    try:
        report = await client.async_check_session()
    except Exception as err:  # noqa: BLE001
        message = "Amazon session check failed"
        if session_unavailable(err):
            message = "Alexa session unavailable: reconfigure Alexa Surface Manager"
        elif str(err).startswith("Alexa throttled the "):
            message = "Alexa throttled the session check"
        report = {
            "generated_at": datetime.now().isoformat(timespec="seconds"),
            "status": "error",
            "ok": False,
            "http_status": None,
            "counts": {"endpoints": 0, "errors": 1},
            "error": message,
        }
    if runtime.get(DATA_CLIENT) is not client or hass.data.get(DOMAIN) is not runtime:
        return
    path = await client.async_write_report(SERVICE_CHECK_ALEXA_SESSION, report, output_dir)
    if runtime.get(DATA_CLIENT) is not client or hass.data.get(DOMAIN) is not runtime:
        return
    runtime["last_check_alexa_session"] = report
    hass.bus.async_fire(
        EVENT_REPORT,
        {"service": SERVICE_CHECK_ALEXA_SESSION, "path": path, "counts": report["counts"]},
    )
