"""Config flow for AlexaSurfaceManager."""

from __future__ import annotations

import json
import logging
import time
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.data_entry_flow import section
from homeassistant.helpers.selector import ObjectSelector, SelectSelector, TextSelector

from . import amazon_auth
from .amazon_auth import (
    AUTH, MARKETPLACES, InvalidRedirect, async_register, async_revoke, enrollment_domain,
    login_url, supported_library, valid_auth,
)
from .const import CONF_ACCOUNT, CONF_OUTPUT_DIR, CONF_ROOM_NAME_MAP, DEFAULT_OUTPUT_DIR, DOMAIN
from .report_helpers import ServiceValidationError, _report_directory, is_public_report_dir

_ADVANCED = "advanced"
_ROWS = "room_rows"
_FIXED_POLICIES = "fixed_policies"
_MARKET = "marketplace"
_LOCAL = "local"
_REDIRECT = "redirect_url"
_FLOW_TTL = 600
_LOGGER = logging.getLogger(__name__)


async def _revoke_unused(hass: Any, registration: Mapping[str, Any]) -> None:
    """Warn if an unused registration may remain active. Keep account data private."""
    if not await async_revoke(hass, registration):
        _LOGGER.warning(
            "Could not revoke an unused ASM sign-in. Review registered devices in your Amazon account"
        )


def _parse_room_map(value: str | None) -> dict[str, str]:
    if not value:
        return {}
    parsed = json.loads(value)
    if not isinstance(parsed, dict):
        raise ValueError("room_name_map must be a JSON object")
    return {str(key): str(item) for key, item in parsed.items()}


def _room_map_text(options: Mapping[str, Any]) -> str:
    mapping = options.get(CONF_ROOM_NAME_MAP) or {}
    return json.dumps(mapping, ensure_ascii=False, indent=2) if mapping else ""


def _market_domain(value: Any) -> str:
    """Map HA selector translation keys back to their allowlisted domains."""
    if value == _LOCAL:
        return _LOCAL
    return next((d for d in MARKETPLACES if value in (d, d.replace(".", "_"))), "")


def _market_field(*, local: bool, selected: str = "") -> dict[Any, Any]:
    markets = [name.replace(".", "_") for name in ([selected] if selected else MARKETPLACES)]
    if local:
        markets.append(_LOCAL)
    field = vol.Required(_MARKET, description={"suggested_value": selected.replace(".", "_")} if selected else {})
    return {field: SelectSelector({"options": markets, "mode": "dropdown", "translation_key": _MARKET})}


def _form_schema(
    previous: Mapping[str, Any], submitted: dict[str, Any] | None,
    *, setup: bool, expanded: bool, confirm_policies: bool = False,
) -> vol.Schema:
    """Keep local settings separate from browser sign-in."""
    fields = _market_field(local=True) if setup else {}
    if confirm_policies:
        fields[vol.Optional(_FIXED_POLICIES, default=False)] = bool
    values = submitted or {}
    advanced = values.get(_ADVANCED, values)
    if not isinstance(advanced, dict):
        advanced = {}
    mapping = previous.get(CONF_ROOM_NAME_MAP) or {}
    rows = [{"area": area, "room": room} for area, room in mapping.items()]

    def field(name: str, fallback: Any) -> vol.Optional:
        value = advanced.get(name, fallback)
        return vol.Optional(name, description={
            "suggested_value": value if isinstance(value, type(fallback)) else fallback,
        })

    fields[vol.Optional(_ADVANCED)] = section(
        vol.Schema({
            field(CONF_OUTPUT_DIR, previous.get(CONF_OUTPUT_DIR, DEFAULT_OUTPUT_DIR)): str,
            field(_ROWS, rows): ObjectSelector({
                "multiple": True,
                "translation_key": _ROWS,
                "label_field": "area",
                "description_field": "room",
                "fields": {
                    "area": {"selector": TextSelector(), "required": True},
                    "room": {"selector": TextSelector(), "required": True},
                },
            }),
            field(CONF_ROOM_NAME_MAP, _room_map_text(previous)): TextSelector({"multiline": True}),
        }),
        {"collapsed": not expanded},
    )
    # Legacy clients send output_dir and room_name_map at the top level.
    # _settings explicitly validates those fields before creating an entry.
    return vol.Schema(fields, extra=vol.ALLOW_EXTRA)


async def _settings(
    hass: Any,
    values: dict[str, Any], previous: Mapping[str, Any], errors: dict[str, str],
) -> dict[str, Any]:
    """Normalize native sections and legacy flat input into the same storage contract."""
    advanced = values.get(_ADVANCED, values)
    if not isinstance(advanced, dict) or values.keys() - {_ADVANCED, CONF_OUTPUT_DIR, CONF_ROOM_NAME_MAP} or (
        _ADVANCED in values and (CONF_OUTPUT_DIR in values or CONF_ROOM_NAME_MAP in values)
    ):
        errors["base"] = "mixed_settings"
        return {}
    output = advanced.get(CONF_OUTPUT_DIR, previous.get(CONF_OUTPUT_DIR, DEFAULT_OUTPUT_DIR))
    if not isinstance(output, str) or (output and not output.strip()) or is_public_report_dir(None, output):
        errors["base"] = "invalid_output_dir"
        return {}
    # Use the same path rules as the writer, including link checks. Leave
    # the default folder lazy so setup never needs to create it.
    if output and output != DEFAULT_OUTPUT_DIR:
        try:
            await hass.async_add_executor_job(_report_directory, Path(hass.config.path()), output)
        except (ServiceValidationError, OSError, RuntimeError, ValueError):
            errors["base"] = "invalid_output_dir"
            return {}
    original = previous.get(CONF_ROOM_NAME_MAP) or {}
    mapping = original
    if CONF_ROOM_NAME_MAP in advanced:
        try:
            text = advanced[CONF_ROOM_NAME_MAP]
            if not isinstance(text, str):
                raise ValueError
            mapping = _parse_room_map(text)
        except ValueError:
            errors["base" if _ADVANCED in values else CONF_ROOM_NAME_MAP] = "invalid_room_name_map"
            return {}
    if _ADVANCED in values and _ROWS in advanced:
        rows = {}
        for row in advanced[_ROWS]:
            area, room = row.get("area", ""), row.get("room", "")
            # Beta.2 JSON keys and values are literal names. A prefilled row
            # must not silently change when a different row or the JSON is edited.
            if area not in original:
                area, room = area.strip(), room.strip()
            elif room != original[area]:
                room = room.strip()
            if not area or not room or area in rows:
                errors["base"] = "invalid_room_rows"
                return {}
            rows[area] = room
        if rows != original:
            if mapping != original and rows != mapping:
                errors["base"] = "conflicting_room_map"
                return {}
            mapping = rows
    return {CONF_OUTPUT_DIR: output or DEFAULT_OUTPUT_DIR, CONF_ROOM_NAME_MAP: mapping}


class AlexaSurfaceManagerConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a AlexaSurfaceManager config flow."""

    VERSION = 1

    _target: Any = None
    _attempt: Any = None
    _linking = False

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> config_entries.FlowResult:
        """Create a local-only installation or independently enroll with Amazon."""
        errors: dict[str, str] = {}
        if user_input is not None:
            values = dict(user_input)
            market = _market_domain(values.pop(_MARKET, _LOCAL))
            if market not in (*MARKETPLACES, _LOCAL):
                errors[_MARKET] = "invalid_marketplace"
            self._options = await _settings(self.hass, values, {}, errors)
            if not errors:
                await self.async_set_unique_id(DOMAIN)
                self._abort_if_unique_id_configured()
                if market == _LOCAL:
                    return self.async_create_entry(
                        title="Alexa Surface Manager", data={CONF_ACCOUNT: "", _FIXED_POLICIES: True}, options=self._options,
                    )
                self._market = market
                return await self.async_step_amazon()
        return self.async_show_form(
            step_id="user", data_schema=_form_schema({}, user_input, setup=True, expanded=bool(errors)),
            errors=errors,
        )

    async def async_step_reconfigure(self, user_input: dict[str, Any] | None = None) -> config_entries.FlowResult:
        """Link a local-only or legacy entry without losing its options."""
        self._target = self._get_reconfigure_entry()
        original = self._target.data.get(AUTH)
        selected = original["domain"] if valid_auth(original) else ""
        errors = {}
        if user_input is not None:
            market = _market_domain(user_input.get(_MARKET))
            if market in MARKETPLACES and (not selected or market == selected):
                self._market = market
                return await self.async_step_amazon()
            errors[_MARKET] = "invalid_marketplace"
        return self.async_show_form(
            step_id="reconfigure", data_schema=vol.Schema(_market_field(local=False, selected=selected)),
            errors=errors,
        )

    async def async_step_reauth(self, entry_data: Mapping[str, Any]) -> config_entries.FlowResult:
        """Ask the user to renew the existing ASM enrollment on its original domain."""
        self._target = self._get_reauth_entry()
        original = self._target.data.get(AUTH)
        if not valid_auth(original):
            return self.async_abort(reason="invalid_auth")
        self._market = original["domain"]
        return await self.async_step_amazon()

    async def async_step_amazon(self, user_input: dict[str, Any] | None = None) -> config_entries.FlowResult:
        """Only Amazon receives the user's password and any MFA challenge."""
        errors: dict[str, str] = {}
        alexapy = await amazon_auth.async_library(self.hass)
        if not supported_library(alexapy):
            return self.async_abort(reason="incompatible_library")
        if user_input is None:
            self._initial_auth = self._target.data.get(AUTH) if self._target else None
        else:
            if self._linking:
                return self.async_abort(reason="already_in_progress")
            if self._attempt is None or time.monotonic() >= self._expires:
                errors["base"] = "expired_sign_in"
            else:
                attempt, self._attempt = self._attempt, None
                self._linking = True
                try:
                    auth = await async_register(
                        self.hass, attempt, user_input.get(_REDIRECT, ""), market=self._market, alexapy=alexapy,
                    )
                except InvalidRedirect:
                    errors["base"] = "invalid_redirect"
                except Exception:  # noqa: BLE001 - never forward raw provider details
                    errors["base"] = "cannot_connect"
                else:
                    return await self._finish_enrollment(auth)
                finally:
                    self._linking = False
        # A new verifier for every attempt, including failed exchanges.
        self._attempt = alexapy.EnrollmentFlow(domain=enrollment_domain(self._market))
        self._expires = time.monotonic() + _FLOW_TTL
        return self.async_show_form(
            step_id="amazon", errors=errors,
            description_placeholders={
                "login_url": login_url(self._attempt, self._market), "marketplace": self._market,
                "login_host": f"www.{self._attempt.domain}",
            },
            data_schema=vol.Schema({
                vol.Required(_REDIRECT): TextSelector({"type": "password", "autocomplete": "off"}),
            }),
        )

    async def _finish_enrollment(self, auth: dict[str, Any]) -> config_entries.FlowResult:
        """Link exactly one account. Preserve the existing config entry and options."""
        if not auth.get("customer_id") or not auth["customer_id"].strip():
            await _revoke_unused(self.hass, auth)
            return self.async_abort(reason="missing_identity")
        data = {CONF_ACCOUNT: "", AUTH: auth}
        if self._target is None:
            try:
                self._abort_if_unique_id_configured()
            except Exception:
                # A concurrent setup may have won while the browser was open.
                await _revoke_unused(self.hass, auth)
                raise
            return self.async_create_entry(
                title="Alexa Surface Manager", data={**data, _FIXED_POLICIES: True}, options=self._options,
            )
        entry = self._target
        old = entry.data.get(AUTH)
        # A browser sign-in can finish after the entry was removed, replaced
        # or reconfigured. Never attach credentials to an obsolete entry.
        if self.hass.config_entries.async_get_entry(entry.entry_id) is not entry or old != self._initial_auth:
            await _revoke_unused(self.hass, auth)
            return self.async_abort(reason="stale_enrollment")
        if valid_auth(old) and (
            old["domain"] != auth["domain"] or old.get("customer_id") != auth.get("customer_id")
        ):
            await _revoke_unused(self.hass, auth)
            return self.async_abort(reason="wrong_account")
        # Never reuse the old selector. Options continue to belong to this entry.
        options = {k: v for k, v in entry.options.items() if k != CONF_ACCOUNT}
        result = self.async_update_and_abort(entry, data={**entry.data, **data}, options=options)
        if valid_auth(old) and old["refresh_token"] != auth["refresh_token"]:
            await _revoke_unused(self.hass, old)
        return result

    async def async_step_import(self, import_config: dict[str, Any] | None = None) -> config_entries.FlowResult:
        """Create a config entry from legacy YAML configuration.

        Single-instance: aborts if a AlexaSurfaceManager entry already exists. Maps
        account -> entry.data and output_dir/room_name_map -> entry.options,
        preserving defaults for missing optional fields.
        """
        conf = import_config or {}
        await self.async_set_unique_id(DOMAIN)
        self._abort_if_unique_id_configured()

        room_map = conf.get(CONF_ROOM_NAME_MAP)
        if not isinstance(room_map, dict):
            room_map = {}
        return self.async_create_entry(
            title="Alexa Surface Manager",
            data={CONF_ACCOUNT: conf.get(CONF_ACCOUNT) or ""},
            options={
                CONF_OUTPUT_DIR: conf.get(CONF_OUTPUT_DIR) or DEFAULT_OUTPUT_DIR,
                CONF_ROOM_NAME_MAP: {str(k): str(v) for k, v in room_map.items()},
            },
        )

    @staticmethod
    def async_get_options_flow(config_entry: config_entries.ConfigEntry) -> config_entries.OptionsFlow:
        """Return the options flow."""
        return AlexaSurfaceManagerOptionsFlow(config_entry)


class AlexaSurfaceManagerOptionsFlow(config_entries.OptionsFlow):
    """Handle AlexaSurfaceManager options."""

    def __init__(self, config_entry: config_entries.ConfigEntry) -> None:
        self._config_entry = config_entry

    async def async_step_init(self, user_input: dict[str, Any] | None = None) -> config_entries.FlowResult:
        """Manage options."""
        errors: dict[str, str] = {}
        previous = self._config_entry.options
        directory = previous.get(CONF_OUTPUT_DIR) or DEFAULT_OUTPUT_DIR
        approved = previous.get(_FIXED_POLICIES) is True
        needs_review = (
            directory != DEFAULT_OUTPUT_DIR and not approved
            and self._config_entry.data.get(_FIXED_POLICIES) is not True
        )
        if user_input is not None:
            values = dict(user_input)
            if needs_review:
                approved = values.pop(_FIXED_POLICIES, False) is True
            settings = await _settings(self.hass, values, previous, errors)
            if not errors and needs_review and not approved and settings[CONF_OUTPUT_DIR] != directory:
                errors[_FIXED_POLICIES] = "policy_review_required"
            if not errors:
                # A legacy entry using the default folder already uses the
                # fixed policy paths. Changing only its report destination
                # must not turn it into an unreviewed legacy custom folder.
                if approved or (
                    directory == DEFAULT_OUTPUT_DIR
                    and settings[CONF_OUTPUT_DIR] != directory
                    and self._config_entry.data.get(_FIXED_POLICIES) is not True
                ):
                    settings[_FIXED_POLICIES] = True
                return self.async_create_entry(title="", data=settings)
        return self.async_show_form(
            step_id="init", data_schema=_form_schema(
                previous, user_input, setup=False, expanded=bool(errors), confirm_policies=needs_review,
            ),
            errors=errors,
        )
