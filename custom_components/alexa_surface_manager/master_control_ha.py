"""Control explicitly paired lights via Home Assistant states and actions."""
from __future__ import annotations

import asyncio
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from homeassistant.exceptions import HomeAssistantError

from .const import DATA_CLIENT, DOMAIN
from .master_control import MasterController, MasterControlError
from .policy_paths import fixed_policy_path
from .report_helpers import ServiceValidationError
from .semantic_model import semantic_models_from_policy_payload, semantic_policy_shape_errors

EVENT_MASTER_CONTROL = f"{DOMAIN}_master_control"

# Only fixed guidance for checks made before any command is sent. Never
# interpolate a private path, entity identifier, YAML fragment or SDK text.
_SETUP_ERRORS = {
    "ha_state_binding_invalid": (
        "Verifica che la lampadina sia registrata con l'integrazione indicata in "
        "ha_state_platform e che sia abilitata in Home Assistant."
    ),
    "semantic_policy_missing": (
        "Manca semantic_devices.yaml. Configura l'abbinamento della luce master "
        "nella cartella dati di Alexa Surface Manager prima di riprovare."
    ),
    "semantic_policy_unreadable": "Verifica i permessi di lettura di semantic_devices.yaml.",
    "invalid_semantic_policy": "Controlla il formato di semantic_devices.yaml e convalida gli abbinamenti.",
    "missing_or_ambiguous_master_binding": "Definisci un solo abbinamento per la luce master in semantic_devices.yaml.",
    "master_binding_mismatch": "Verifica che relè e luce corrispondano all'abbinamento in semantic_devices.yaml.",
    "bound_entity_not_found": "Verifica che luce master, relè e lampadina siano presenti in Home Assistant.",
    "feature_must_be_registered_matter_light": (
        "Seleziona una luce registrata con l'integrazione Matter di Home Assistant. "
        "Questo requisito vale anche per l'anteprima."
    ),
    "unsupported_light_feature": (
        "La lampadina non dichiara la funzione richiesta. Controlla le modalità colore in Home Assistant."
    ),
    "temperature_out_of_range": "Scegli una temperatura entro i limiti in kelvin dichiarati dalla lampadina.",
}


class MasterBoundaryError(ValueError):
    """Fixed, public-safe boundary code; SDK exceptions never use this type."""


@dataclass(slots=True)
class _PairRequests:
    """Track arrival order only while calls for this relay and bulb overlap."""

    issued: int = 0
    accepted: int = 0
    active: int = 0


def declared_light_features(attrs: dict[str, Any]) -> set[str] | None:
    """Only rule out commands when HA provides an unambiguous set of modes."""
    raw = attrs.get("supported_color_modes")
    if not isinstance(raw, (list, tuple, set, frozenset)) or not raw:
        return None
    modes = {str(mode).strip().casefold() for mode in raw}
    color = {"hs", "xy", "rgb", "rgbw", "rgbww"}
    if modes - color - {"onoff", "brightness", "white", "color_temp"}:
        return None
    features = set()
    if modes - {"onoff"}:
        features.add("brightness")
    if "color_temp" in modes:
        features.add("color_temperature")
    if modes & color:
        features.add("color")
    return features


def _check_light_capabilities(attrs: dict[str, Any], required: set[str], kelvin: int | None) -> None:
    available = declared_light_features(attrs)
    if available is not None and required - available:
        raise MasterBoundaryError("unsupported_light_feature")
    if kelvin is None:
        return
    # Allow the same rounding margin as the mired-to-kelvin readback.
    low, high = attrs.get("min_color_temp_kelvin"), attrs.get("max_color_temp_kelvin")
    tolerance = max(50, kelvin // 100)
    if ((type(low) is int and low > 0 and kelvin < low - tolerance)
            or (type(high) is int and high > 0 and kelvin > high + tolerance)):
        raise MasterBoundaryError("temperature_out_of_range")


def declared_binding(payload: Any, master: str, power: str, feature: str) -> dict[str, Any]:
    """Reject missing/duplicate master declarations and broadened bindings."""
    if not isinstance(payload, dict) or semantic_policy_shape_errors(payload):
        raise MasterBoundaryError("invalid_semantic_policy")
    models, errors = semantic_models_from_policy_payload(payload, source_path="semantic policy")
    if errors:
        raise MasterBoundaryError("invalid_semantic_policy")
    matches = [m for m in models if m["master_entity"] == master]
    if len(matches) != 1:
        raise MasterBoundaryError("missing_or_ambiguous_master_binding")
    model = matches[0]
    if model["power_entities"] != [power] or model["feature_entities"] != [feature]:
        raise MasterBoundaryError("master_binding_mismatch")
    if len({master, power, feature}) != 3:
        raise MasterBoundaryError("recursive_master_binding")
    return model


def _observable_state(state: Any, *, relay: bool) -> bool:
    """A restored value is not a new report. A relay must confirm actual power."""
    return bool(state and not state.attributes.get("restored")
                and not (relay and state.attributes.get("assumed_state")))


def _white_to_color(data: dict[str, Any], attrs: dict[str, Any]) -> dict[str, Any]:
    """Avoid stale saturation when a dual-mode Matter bulb leaves white mode."""
    modes = attrs.get("supported_color_modes")
    if (attrs.get("color_mode") != "color_temp" or not isinstance(modes, (list, tuple, set, frozenset))
            or "xy" not in modes or "hs" not in modes):
        return data
    # Keep the original command for desaturated colors and black. Never
    # resend a command or change the values used to verify its feedback.
    if "hs_color" in data:
        hue, saturation = data["hs_color"]
    elif "rgb_color" in data:
        from homeassistant.util.color import color_RGB_to_hs

        hue, saturation = color_RGB_to_hs(*data["rgb_color"])
    else:
        return data
    if saturation < 99:
        return data
    from homeassistant.util.color import color_hs_to_xy, color_xy_to_hs

    xy = color_hs_to_xy(hue, saturation)
    # Converting to XY is lossy for some hues. Use it only when the
    # round trip still satisfies the original command's tolerances.
    sample = {"attributes": {"color_mode": "xy", "hs_color": color_xy_to_hs(*xy)}}
    if not MasterController.matches_color(sample, data):
        return data
    converted = {k: v for k, v in data.items() if k not in ("rgb_color", "hs_color")}
    return {**converted, "xy_color": xy}


class HAStatePort:
    """Observe HA reports only. Never assume a cached value is a new device read."""

    def __init__(self, hass: Any, context: Any, feature: str, platform: str) -> None:
        from homeassistant.helpers import entity_registry as er

        self.hass = hass
        self.context = context
        self.feature = feature
        self.platform = platform
        self.registry = er.async_get(hass)
        self.identity = self._identity()

    def _identity(self) -> tuple[str, ...]:
        entry = self.registry.async_get(self.feature)
        # Legacy bindings omit a platform. Keep them restricted to a registered
        # Matter light and pin its public registry identity throughout the call.
        if self.platform == "matter":
            if (not entry or entry.platform != "matter" or entry.disabled_by
                    or not entry.unique_id or not entry.config_entry_id or not entry.device_id):
                raise MasterBoundaryError("feature_must_be_registered_matter_light")
            return entry.platform, entry.unique_id, entry.config_entry_id, entry.device_id
        if (not entry or entry.platform != self.platform or not entry.unique_id
                or self.platform in {"group", "template"} or entry.disabled_by):
            raise MasterBoundaryError("ha_state_binding_invalid")
        return entry.platform, entry.unique_id

    def state(self, entity_id: str) -> dict[str, Any]:
        if entity_id == self.feature and self._identity() != self.identity:
            raise MasterBoundaryError("ha_state_binding_invalid")
        state = self.hass.states.get(entity_id)
        if not _observable_state(state, relay=entity_id != self.feature):
            return {"state": "unknown", "attributes": {}}
        return {"state": state.state, "attributes": dict(state.attributes),
                "reported": state.last_reported, "changed": state.last_changed}

    async def call(self, domain: str, service: str, data: dict[str, Any]) -> None:
        # If the bulb disappears, still allow the independent power-off.
        if (data["entity_id"] == self.feature or service == "turn_on") and self._identity() != self.identity:
            raise MasterBoundaryError("ha_state_binding_invalid")
        if data["entity_id"] == self.feature and service == "turn_on":
            # Re-evaluate the capabilities once the bulb has reconnected.
            required = {name for key, name in _FEATURE_KEYS.items() if key in data}
            attrs = self.state(self.feature)["attributes"]
            _check_light_capabilities(attrs, required, data.get("color_temp_kelvin"))
            if self.platform == "matter":
                data = _white_to_color(data, attrs)
        await asyncio.wait_for(self.hass.services.async_call(
            domain, service, data, blocking=True, context=self.context), timeout=10)


_FEATURE_KEYS = {"brightness": "brightness", "color_temp_kelvin": "color_temperature",
                 "hs_color": "color", "rgb_color": "color"}


async def _binding_from_policy(hass: Any, data: dict[str, Any]) -> dict[str, Any]:
    root = Path(hass.config.config_dir)

    def read() -> Any:
        try:
            path = fixed_policy_path(root, None, "semantic_devices.yaml")
            return yaml.safe_load(path.read_text(encoding="utf-8-sig"))
        except FileNotFoundError:
            raise MasterBoundaryError("semantic_policy_missing") from None
        except (HomeAssistantError, OSError):
            raise MasterBoundaryError("semantic_policy_unreadable") from None
        except (UnicodeError, yaml.YAMLError):
            raise MasterBoundaryError("invalid_semantic_policy") from None

    payload = await hass.async_add_executor_job(read)
    return declared_binding(payload, data["master_entity"], data["power_entity"], data["feature_entity"])


async def handle_control_master_light(hass: Any, call: Any) -> None:
    """Closed runtime service; dry-run by default and never a panel action."""
    data = dict(call.data)
    master = data["master_entity"]
    summary = {"master_entity": master, "operation": data["operation"], "execute": bool(data.get("execute"))}
    order = None
    try:
        if data.get("execute") and not data.get("confirm"):
            raise MasterBoundaryError("execute_confirmation_required")
        if not master.startswith("light.") or not data["feature_entity"].startswith("light.") or data["power_entity"].split(".", 1)[0] not in {"switch", "light"}:
            raise MasterBoundaryError("invalid_master_entity_domains")
        if data.get("execute"):
            # Policy reads can finish out of order. An older request must
            # never switch a light back on after a newer validated shutdown.
            state = hass.data.setdefault(DOMAIN, {})
            client = state.get(DATA_CLIENT)
            pair = (data["power_entity"], data["feature_entity"])
            pending = state.setdefault("_master_requests", {})
            order = pending.setdefault(pair, _PairRequests())
            order.issued += 1
            order.active += 1
            sequence = order.issued
        registry_model = await _binding_from_policy(hass, data)
        for entity_id in (master, data["power_entity"], data["feature_entity"]):
            if hass.states.get(entity_id) is None:
                raise MasterBoundaryError("bound_entity_not_found")
        payload = {key: data[key] for key in ("brightness", "color_temp_kelvin", "hs_color", "rgb_color") if data.get(key) is not None}
        if sum(key in payload for key in ("color_temp_kelvin", "hs_color", "rgb_color")) > 1:
            raise MasterBoundaryError("conflicting_color_parameters")
        required_features = {_FEATURE_KEYS[key] for key in payload}
        if not required_features <= set(registry_model["supported_features"]):
            raise MasterBoundaryError("feature_not_declared_in_binding")
        if data["operation"] == "turn_off" and payload:
            raise MasterBoundaryError("turn_off_does_not_accept_light_parameters")
        port = HAStatePort(hass, call.context, data["feature_entity"], registry_model.get("ha_state_platform", "matter"))
        summary["feedback"] = "ha_state"
        if required_features:
            attrs = dict(hass.states.get(data["feature_entity"]).attributes)
            _check_light_capabilities(attrs, required_features, payload.get("color_temp_kelvin"))
        if order is None:
            hass.bus.async_fire(EVENT_MASTER_CONTROL, {**summary, "status": "preview", "binding_verified": True})
            return
        if (hass.data.get(DOMAIN) is not state or state.get(DATA_CLIENT) is not client
                or sequence < order.accepted):
            hass.bus.async_fire(EVENT_MASTER_CONTROL, {**summary, "status": "superseded",
                                                       "refreshed": False, "readiness_verified": False, "warnings": []})
            return
        # Only a validated execution supersedes earlier requests. The
        # controller still handles interruptions during actual device I/O.
        order.accepted = sequence
        controller = state.setdefault("master_controller", MasterController())
        outcome = await controller.control(master, data["power_entity"], data["feature_entity"], data["operation"], payload, port)
        if (hass.data.get(DOMAIN) is state and state.get(DATA_CLIENT) is client
                and order.accepted == sequence):
            state.setdefault("last_master_outcomes", {})[master] = outcome
        hass.bus.async_fire(EVENT_MASTER_CONTROL, {**summary, **outcome})
    except Exception as exc:
        code = exc.code if isinstance(exc, MasterControlError) else str(exc) if isinstance(exc, MasterBoundaryError) else type(exc).__name__
        # ValueError messages in this boundary are fixed internal codes, but
        # SDK errors can include private identifiers: expose only their class.
        if not isinstance(code, str) or not code.replace("_", "").isalnum():
            code = type(exc).__name__
        if isinstance(exc, MasterBoundaryError) and code in _SETUP_ERRORS:
            message = _SETUP_ERRORS[code]
            hass.bus.async_fire(EVENT_MASTER_CONTROL, {**summary, "status": "failed", "error": code, "message": message})
            raise ServiceValidationError(message) from None
        hass.bus.async_fire(EVENT_MASTER_CONTROL, {**summary, "status": "failed", "error": code})
        raise HomeAssistantError(f"Master light control failed: {code}") from exc
    finally:
        if order is not None:
            order.active -= 1
            if not order.active:
                del pending[pair]
            if not pending:
                state.pop("_master_requests", None)
