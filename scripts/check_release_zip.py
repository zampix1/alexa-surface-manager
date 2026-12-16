"""Compare a manual ASM ZIP with the Marketplace source archive at a Git ref.

Usage: python scripts/check_release_zip.py REVISION PATH_TO_ZIP
Checks local files only. No imports from the selected revision, no extraction.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
from pathlib import Path
import stat
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "custom_components/alexa_surface_manager/"


def _files(archive: zipfile.ZipFile) -> dict[str, bytes]:
    files = {}
    seen = set()
    for entry in archive.infolist():
        if entry.is_dir():
            continue
        name = entry.filename
        if entry.orig_filename != name or name.casefold() in seen:
            raise ValueError(f"Ambiguous archive entry: {name!r}")
        if stat.S_IFMT(entry.external_attr >> 16) not in (0, stat.S_IFREG):
            raise ValueError(f"Expected a regular file: {name!r}")
        seen.add(name.casefold())
        files[name] = hashlib.sha256(archive.read(entry)).digest()
    return files


def check_release_zip(revision: str, package: Path) -> tuple[str, int]:
    """Fail if the release ZIP would install different files from this commit."""
    commit = subprocess.check_output(
        ["git", "rev-parse", "--verify", "--end-of-options", revision + "^{commit}"],
        cwd=ROOT, text=True,
    ).strip()
    raw = subprocess.check_output(
        ["git", "archive", "--format=zip", commit, "--", "custom_components", "hacs.json"],
        cwd=ROOT,
    )
    with zipfile.ZipFile(io.BytesIO(raw)) as source:
        metadata = json.loads(source.read("hacs.json"))
        if not isinstance(metadata, dict):
            raise ValueError("Expected an object in hacs.json")
        if any(metadata.get(key) for key in ("zip_release", "filename", "content_in_root")):
            raise ValueError("This check requires a component installed from source")
        expected = _files(source)
        del expected["hacs.json"]
    if PREFIX + "manifest.json" not in expected or any(
        not name.startswith(PREFIX) for name in expected
    ):
        raise ValueError("Expected a single ASM component in the source archive")
    with zipfile.ZipFile(package) as manual:
        actual = _files(manual)
    if actual != expected:
        missing = sorted(expected.keys() - actual.keys())
        extra = sorted(actual.keys() - expected.keys())
        changed = sorted(k for k in expected.keys() & actual.keys() if expected[k] != actual[k])
        raise ValueError(
            f"ZIP differs from {commit}: missing={missing}, extra={extra}, changed={changed}"
        )
    return commit, len(actual)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision")
    parser.add_argument("package", type=Path)
    args = parser.parse_args()
    try:
        sha, count = check_release_zip(args.revision, args.package)
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError, zipfile.BadZipFile) as exc:
        parser.error(str(exc))
    print(f"Marketplace and manual ZIP match {sha} ({count} files)")
