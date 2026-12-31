"""Read-only report helpers. Run all filesystem work in an executor."""

from __future__ import annotations

import hashlib
import heapq
import json
import re
import stat
from pathlib import Path
from typing import TYPE_CHECKING, Any

from homeassistant.exceptions import HomeAssistantError

if TYPE_CHECKING:
    from homeassistant.core import ServiceCall

try:
    from homeassistant.exceptions import ServiceValidationError as _HAValidationError
except ImportError:  # Older cores and lightweight test doubles.
    _HAValidationError = HomeAssistantError


class ServiceValidationError(_HAValidationError):
    """ASM input rejection with a fixed, public-safe message for the panel."""


def _parse_json_report(content: bytes) -> dict[str, Any]:
    """Every ASM report is a JSON object, including previews and apply sources."""
    try:
        report = json.loads(content.decode("utf-8"))
    except (ValueError, RecursionError):
        raise ServiceValidationError("Select a valid JSON source report.") from None
    if not isinstance(report, dict):
        raise ServiceValidationError("Select a JSON source report containing an object.")
    return report


def _read_json_path(path: Path) -> dict[str, Any]:
    return _parse_json_report(path.read_bytes())


def _missing_optional_file(path: Path) -> bool:
    """Absence is optional; unreadable paths and dangling links are errors."""
    try:
        path.lstat()
    except FileNotFoundError:
        return True
    except OSError:
        # Leave diagnostics to the normal path validation and file reader.
        return False
    return False


def _latest_report_paths(config_path: Path, output_dir: str, prefix: str, count: int) -> list[Path]:
    """Keep only the newest files, without sorting the entire report history."""
    if not re.fullmatch(r"[a-zA-Z0-9_.-]+", prefix):
        raise ServiceValidationError("Use a report prefix without wildcards or directory separators.")
    report_dir = _report_directory(config_path, output_dir)
    return heapq.nlargest(count, report_dir.glob(f"{prefix}_*.json"), key=_report_mtime)


def _report_mtime(path: Path) -> int:
    """Reject symbolic links, hard links and special files before reading a report."""
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise ServiceValidationError("Expected a regular, unlinked report file.")
    return info.st_mtime_ns


def _checked_location(config_path: Path, raw_path: Any, label: str) -> Path:
    """Keep caller-selected files away from HA storage, including via aliases."""
    root = config_path.resolve()
    candidate = Path(str(raw_path))
    if candidate.is_absolute():
        if not candidate.is_relative_to(root):
            raise ServiceValidationError(f"{label} must be inside the configuration directory.")
        candidate = candidate.relative_to(root)
    if candidate.anchor or any(
        part.startswith(".") or ":" in part or part.rstrip(" .") != part
        for part in candidate.parts
    ):
        raise ServiceValidationError(f"Invalid or private {label} path.")
    candidate = root / candidate
    try:
        if candidate.resolve() != candidate or candidate.is_symlink() or candidate.is_junction():
            raise ServiceValidationError(f"{label} path must not use links.")
    except (OSError, RuntimeError, ValueError):
        raise ServiceValidationError(f"Cannot check {label} path.") from None
    return candidate


def is_public_report_dir(config_path: Path | None, raw_dir: Any) -> bool:
    """Reject the web-served directory without doing I/O on HA's event loop."""
    path = Path(str(raw_dir).replace("\\", "/"))
    if path.is_absolute():
        if config_path is None or not path.is_relative_to(config_path):
            return False  # The worker separately enforces config containment.
        path = path.relative_to(config_path)
    return bool(path.parts and path.parts[0].casefold() == "www")


def _report_directory(config_path: Path, raw_dir: Any) -> Path:
    """Resolve report locations in an executor before listing or publishing files."""
    directory = _checked_location(config_path, raw_dir, "report directory")
    if is_public_report_dir(config_path.resolve(), directory):
        raise ServiceValidationError("Choose a private report directory outside www.")
    if directory.exists() and not directory.is_dir():
        raise ServiceValidationError("Expected a report directory.")
    # Keep HA's configured spelling for paths displayed by the panel.
    original = config_path / str(raw_dir)
    return original if original == directory else directory


def _config_child_path(
    config_path: Path, raw_path: Any, *, default_name: str, label: str,
    suffixes: tuple[str, ...] = (".yaml", ".yml"),
) -> Path:
    candidate = _checked_location(config_path, raw_path or default_name, label)
    if candidate.suffix.lower() not in suffixes or candidate.stem.casefold() == "secrets":
        raise ServiceValidationError(f"Invalid or private {label} file.")
    try:
        info = candidate.lstat()
    except FileNotFoundError:
        # The reader decides whether a missing file is optional.
        return candidate
    except OSError:
        raise ServiceValidationError(f"Cannot verify {label} file.") from None
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise ServiceValidationError(f"Expected a regular, unlinked {label} file.")
    return candidate


def _source_report_fingerprint(path: Path, call: ServiceCall, *, content: bytes | None = None) -> dict[str, str]:
    """Fingerprint the source report and enforce an optional caller pin.

    Returns ``{"path": ..., "sha256": ...}`` for the apply report's audit trail.
    When the caller passes ``expected_source_hash``, a mismatch raises
    ``ServiceValidationError`` *before* any mutation, so an apply cannot silently run
    against a different (e.g. newer, unapproved) report than the one reviewed.
    Runs in an executor context; the file read stays off the event loop.
    """
    digest = hashlib.sha256(path.read_bytes() if content is None else content).hexdigest()
    expected = call.data.get("expected_source_hash")
    if expected and str(expected).strip().lower() != digest:
        raise ServiceValidationError(
            "The selected report does not match expected_source_hash. "
            "Review a new preview and use the SHA-256 of the approved source report."
        )
    return {"path": str(path), "sha256": digest}


def _read_apply_source(path: Path, call: ServiceCall) -> tuple[dict[str, Any], dict[str, str]]:
    """Parse exactly the bytes checked against the caller's optional pin."""
    content = path.read_bytes()
    source = _source_report_fingerprint(path, call, content=content)
    return _parse_json_report(content), source
