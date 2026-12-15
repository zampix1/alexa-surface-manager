"""Config flow for AlexaSurfaceManager."""

from __future__ import annotations

import json
from typing import Any

import voluptuous as vol

from homeassistant import config_entries

from .const import CONF_ACCOUNT, CONF_OUTPUT_DIR, CONF_ROOM_NAME_MAP, DEFAULT_OUTPUT_DIR, DOMAIN


def _parse_room_map(value: str | None) -> dict[str, str]:
    if not value:
        return {}
    parsed = json.loads(value)
    if not isinstance(parsed, dict):
        raise ValueError("room_name_map must be a JSON object")
    return {str(key): str(item) for key, item in parsed.items()}


def _room_map_text(options: dict[str, Any]) -> str:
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


class AlexaSurfaceManagerConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a AlexaSurfaceManager config flow."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> config_entries.FlowResult:
        """Handle the initial step."""
        errors: dict[str, str] = {}
        if user_input is not None:
            account = (user_input.get(CONF_ACCOUNT) or "").strip()
            error = _account_error(getattr(self, "hass", None), account)
            if error:
                errors[CONF_ACCOUNT] = error
            try:
                room_map = _parse_room_map(user_input.get(CONF_ROOM_NAME_MAP))
            except (json.JSONDecodeError, ValueError):
                errors[CONF_ROOM_NAME_MAP] = "invalid_room_name_map"
            if not errors:
                await self.async_set_unique_id(DOMAIN)
                self._abort_if_unique_id_configured()
                return self.async_create_entry(
                    title="Alexa Surface Manager",
                    data={CONF_ACCOUNT: account},
                    options={
                        CONF_OUTPUT_DIR: user_input.get(CONF_OUTPUT_DIR) or DEFAULT_OUTPUT_DIR,
                        CONF_ROOM_NAME_MAP: room_map,
                    },
                )

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {
                    vol.Optional(CONF_ACCOUNT, default=""): str,
                    vol.Optional(CONF_OUTPUT_DIR, default=DEFAULT_OUTPUT_DIR): str,
                    vol.Optional(CONF_ROOM_NAME_MAP, default=""): str,
                }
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
            account = (user_input.get(CONF_ACCOUNT, current) or "").strip()
            if CONF_ACCOUNT in user_input:
                error = _account_error(self.hass, account)
                if error:
                    errors[CONF_ACCOUNT] = error
            try:
                room_map = _parse_room_map(user_input.get(CONF_ROOM_NAME_MAP))
            except (json.JSONDecodeError, ValueError):
                errors[CONF_ROOM_NAME_MAP] = "invalid_room_name_map"
            if not errors:
                return self.async_create_entry(
                    title="",
                    data={
                        **({CONF_ACCOUNT: account} if account != original else {}),
                        CONF_OUTPUT_DIR: user_input.get(CONF_OUTPUT_DIR, previous.get(CONF_OUTPUT_DIR)) or DEFAULT_OUTPUT_DIR,
                        CONF_ROOM_NAME_MAP: room_map if CONF_ROOM_NAME_MAP in user_input else previous.get(CONF_ROOM_NAME_MAP, {}),
                    },
                )

        return self.async_show_form(
            step_id="init",
            data_schema=vol.Schema(
                {
                    vol.Optional(CONF_ACCOUNT, default=current): str,
                    vol.Optional(
                        CONF_OUTPUT_DIR,
                        default=self._config_entry.options.get(CONF_OUTPUT_DIR, DEFAULT_OUTPUT_DIR),
                    ): str,
                    vol.Optional(CONF_ROOM_NAME_MAP, default=_room_map_text(self._config_entry.options)): str,
                }
            ),
            errors=errors,
        )
