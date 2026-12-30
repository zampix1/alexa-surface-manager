"""Policy files belong to ASM, independently of configurable report locations."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from homeassistant.exceptions import HomeAssistantError

from .const import DOMAIN


def resolve_policy_path(hass: Any, raw_path: Any, filename: str) -> str:
    """Return a path for display or validation. No filesystem access on this path."""
    if filename not in {"ignore.yaml", "semantic_devices.yaml"}:
        raise HomeAssistantError("Unknown ASM policy")
    return str(raw_path or Path(DOMAIN) / filename)


def fixed_policy_path(config_path: Path, raw_path: Any, filename: str) -> Path:
    """Validate before reads and writes in an executor. Never follow policy links."""
    root = config_path.resolve()
    relative = Path(resolve_policy_path(None, None, filename))
    expected = root / relative
    if raw_path and Path(str(raw_path)) not in (relative, expected):
        raise HomeAssistantError(f"ASM policy location is fixed at {relative.as_posix()}")
    try:
        # Check both components, including dangling links and Windows junctions.
        for item in (expected.parent, expected):
            if item.is_symlink() or item.is_junction() or item.resolve() != item:
                raise HomeAssistantError("ASM policy links are not supported")
        if expected.exists() and (not expected.is_file() or expected.stat().st_nlink != 1):
            raise HomeAssistantError("ASM requires a regular, unlinked policy file")
    except (OSError, RuntimeError) as err:
        raise HomeAssistantError("Cannot verify ASM policy location") from err
    return expected
