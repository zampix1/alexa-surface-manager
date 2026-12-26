"""Config flow for AlexaSurfaceManager."""

from __future__ import annotations

import json
from collections import Counter
from collections.abc import Mapping
from typing import Any

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.data_entry_flow import section
from homeassistant.helpers.selector import ObjectSelector, SelectSelector, TextSelector

from .const import CONF_ACCOUNT, CONF_OUTPUT_DIR, CONF_ROOM_NAME_MAP, DEFAULT_OUTPUT_DIR, DOMAIN

_ADVANCED = "advanced"
_ROWS = "room_rows"
_CLEAR_ACCOUNT = "clear_account"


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


def _account_error(hass: Any, account: str) -> str | None:
    """Mirror the cloud client's exact selector, without opening a session."""
    entries = hass.config_entries.async_entries("alexa_media") if hass else []
    if not entries and not account:
        # Local reports and setup before AMP sign-in remain available.
        return None
    matches = [
        entry for entry in entries
        if not account or str(entry.data.get("email") or "").strip().casefold() == account.casefold()
    ]
    if not matches:
        return "account_not_found"
    if len(matches) != 1:
        return "account_ambiguous"
    if matches[0].disabled_by is not None:
        return "account_disabled"
    return None


def _account_choices(entries: list[Any]) -> list[str]:
    """Only offer exact, enabled, unambiguous accounts already configured locally."""
    addresses = [str(entry.data.get("email") or "").strip() for entry in entries]
    counts = Counter(address.casefold() for address in addresses)
    choices = [
        address for entry, address in zip(entries, addresses, strict=True)
        if address and counts[address.casefold()] == 1 and entry.disabled_by is None
    ]
    return sorted(choices, key=str.casefold)


def _form_schema(
    hass: Any, current: str, previous: Mapping[str, Any], submitted: dict[str, Any] | None,
    *, setup: bool, expanded: bool,
) -> vol.Schema:
    """Offer one local form. Keep any invalid input available for correction."""
    entries = list(hass.config_entries.async_entries("alexa_media")) if hass else []
    choices = _account_choices(entries)
    suggested = choices[0] if setup and len(choices) == 1 else current
    fields = {}
    if entries or current or (submitted or {}).get(CONF_ACCOUNT):
        # A supplied value is always checked against the current AMP entries on submit.
        value = (submitted or {}).get(CONF_ACCOUNT, suggested)
        marker = vol.Optional(CONF_ACCOUNT, description={
            "suggested_value": value if isinstance(value, str) else suggested,
        })
        fields[marker] = SelectSelector({"options": choices, "mode": "dropdown", "custom_value": True})
    if not setup and current:
        # HA omits cleared optional text on submit. Preserve omission for older API
        # clients and let the user explicitly request automatic selection.
        fields[vol.Optional(_CLEAR_ACCOUNT)] = bool

    values = submitted or {}
    advanced = values.get(_ADVANCED, values)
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


def _settings(
    values: dict[str, Any], previous: Mapping[str, Any], errors: dict[str, str],
) -> dict[str, Any]:
    """Normalize native sections and legacy flat input into the same storage contract."""
    advanced = values.get(_ADVANCED, values)
    if values.keys() - {CONF_ACCOUNT, _ADVANCED, CONF_OUTPUT_DIR, CONF_ROOM_NAME_MAP} or (
        _ADVANCED in values and (CONF_OUTPUT_DIR in values or CONF_ROOM_NAME_MAP in values)
    ):
        errors["base"] = "mixed_settings"
        return {}
    output = advanced.get(CONF_OUTPUT_DIR, previous.get(CONF_OUTPUT_DIR, DEFAULT_OUTPUT_DIR))
    if not isinstance(output, str):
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

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> config_entries.FlowResult:
        """Handle the initial step."""
        errors: dict[str, str] = {}
        if user_input is not None:
            value = user_input.get(CONF_ACCOUNT, "")
            account = value.strip() if isinstance(value, str) else ""
            error = _account_error(getattr(self, "hass", None), account)
            if not isinstance(value, str):
                error = "account_not_found"
            if error:
                errors[CONF_ACCOUNT] = error
            settings = _settings(user_input, {}, errors)
            if not errors:
                await self.async_set_unique_id(DOMAIN)
                self._abort_if_unique_id_configured()
                return self.async_create_entry(
                    title="Alexa Surface Manager",
                    data={CONF_ACCOUNT: account},
                    options=settings,
                )

        return self.async_show_form(
            step_id="user",
            data_schema=_form_schema(
                getattr(self, "hass", None), "", {}, user_input,
                setup=True, expanded=bool(errors.keys() - {CONF_ACCOUNT}),
            ),
            errors=errors,
        )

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
        original = self._config_entry.data.get(CONF_ACCOUNT) or ""
        previous = self._config_entry.options
        current = previous.get(CONF_ACCOUNT, original)
        if user_input is not None:
            # Older API clients may submit only the two existing settings.
            settings_input = dict(user_input)
            clear = settings_input.pop(_CLEAR_ACCOUNT, False) if current else False
            value = "" if clear is True else user_input.get(CONF_ACCOUNT, current)
            account = value.strip() if isinstance(value, str) else ""
            if CONF_ACCOUNT in user_input or clear:
                error = _account_error(self.hass, account) if isinstance(value, str) else "account_not_found"
                if error:
                    errors[CONF_ACCOUNT] = error
            settings = _settings(settings_input, previous, errors)
            if not errors:
                return self.async_create_entry(
                    title="",
                    data={
                        **({CONF_ACCOUNT: account} if account != original else {}),
                        **settings,
                    },
                )

        return self.async_show_form(
            step_id="init",
            data_schema=_form_schema(
                self.hass, current, previous, user_input,
                setup=False, expanded=bool(errors.keys() - {CONF_ACCOUNT}),
            ),
            errors=errors,
        )
