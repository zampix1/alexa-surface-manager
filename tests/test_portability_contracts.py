"""Portable controls for the public tree, including this test module.

Keep deployment-specific checks in the private release process. Synthetic
examples are scoped to the entity-name rule. Review PDF revisions separately.
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
import unittest
import zlib

REPO_ROOT = Path(__file__).resolve().parents[1]

SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules",
             ".pytest_cache", ".mypy_cache", ".ruff_cache",
             # Gitignored local working notes — never tracked or packaged.
             "scratchpad"}

# Forbidden anywhere in the repository (case-insensitive).
FORBIDDEN_EVERYWHERE = [
    # Generic patterns only. Never embed actual hostnames or account names.
    r"(?<![\d.])(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}(?![\d.])",
    r"\b[a-z]:[\\/]users[\\/][^\\/\s<>]+[\\/]",
    r"/(?:home|users)/[a-z0-9._-]+/(?:documents|desktop|downloads|\.ssh)/",
    r"\bfile:/{2,3}(?:[a-z]:|users/|home/)",
    r"\b[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:lan|home\.arpa|internal)(?:[/:]|\b)",
    r"\bhttps?://[^/\s:]+:[^/\s@]+@",
    r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
    # Credential material / authorization headers with real-looking tokens.
    r"Authorization:\s*Bearer\s+[A-Za-z0-9_\-]{16,}",
    r"eyJ[A-Za-z0-9_\-]{30,}",  # JWT-shaped blob
    r"x-amzn[-]dat",              # Amazon auth token headers
]

# The legacy integration domain ("fuck_alexa" and its kebab/camel/title-case
# variants) was renamed to "alexa_surface_manager" in R2-B1. Profanity —
# including the legacy domain identifier — may remain ONLY in migration
# history documentation, the changelog, and tests that explicitly exercise
# legacy-path support. It must never reappear in runtime code, metadata,
# active docs or packaging.
LEGACY_DOMAIN = re.compile(
    r"fuck[_ -]?alexa", re.IGNORECASE
)
PROFANITY = re.compile(r"fuck", re.IGNORECASE)
PROFANITY_ALLOWED_FILES = {
    # Migration context in the changelog.
    "CHANGELOG.md",
    # The migration guide documents the legacy → new identifier mapping.
    "MIGRATION.md",
    # Explicit legacy-path compatibility and no-residue coverage.
    "tests/integration/test_r2b1_domain_rename.py",
    # Old-domain detection: proves the release ZIP carries no residue.
    "tests/test_release_package.py",
    # The offline legacy-reference scanner exists to FIND the old domain;
    # its source and tests legitimately carry the literal.
    "scripts/scan_legacy_domain.py",
    "tests/test_scan_legacy_domain.py",
}

# Concrete HA entity ids are restricted to the integration's tests directory,
# apart from the portable contracts and reviewed examples below.
ENTITY_ID = re.compile(
    r"\b(?:light|switch|sensor|binary_sensor|cover|climate|media_player|"
    r"fan|lock|vacuum|script|scene|automation)\.[a-z0-9_]+\b"
)
SYNTHETIC_TEST_FILE = re.compile(
    r"tests/integration/(?:test_[a-z0-9_]+\.py|fixtures/"
    r"(?:guided_panel_states|inventory_after|inventory_before|overview_states|resolve_states)\.json)"
)
# Entity ids the integration itself owns or contractually requires are
# portable, not installation-specific:
# - ``*.alexa_surface_manager_*``: the integration's own sensors/binary sensors.
# - ``script.matter_shelly_master_*``: the shared helper-script contract that
#   the master/feature create plan generates light-template YAML against.
ENTITY_ID_ALLOWED = re.compile(
    r"^(?:[a-z_]+\.alexa_surface_manager_[a-z0-9_]+"
    r"|script\.matter_shelly_master_[a-z0-9_]+"
    # HA service-call names (domain.service) that native_bridge maps
    # directives onto — not entity ids.
    r"|(?:light|switch|cover|climate|lock|scene|script|fan|media_player)\."
    r"(?:turn_on|turn_off|toggle|lock|unlock|set_[a-z_]+)"
    r")$"
)

# Synthetic entity-id examples shown in service UI hints (services.yaml).
# Reviewed one by one; add here consciously, never with real-install ids.
ENTITY_ID_EXAMPLE_ALLOWLIST = {
    "light.lampada_scrivania_studio",
    "switch.shelly1pmminig3_aabbccddeeff_lampada_scrivania_studio_switch_0",
    "light.example_rgbtw",
    "light.striscia_led_esempio",
}

# Documentation placeholders are allowed only in the reviewed file. Keep
# scanning its other entity ids and never authorize this placeholder in runtime.
ENTITY_ID_DOC_EXAMPLE_ALLOWLIST = {
    "docs/RIFERIMENTO_SERVIZI_IT.md": {"light.example"},
}


def _iter_files():
    for path in sorted(REPO_ROOT.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(REPO_ROOT).parts):
            continue
        if path.suffix.lower() == ".pdf":
            continue
        # Compressed pixel bytes can accidentally spell entity IDs. Only the
        # exact, separately verified screenshot files are binary inputs here.
        if path.parent == REPO_ROOT / "docs" / "screenshots" and path.suffix == ".png":
            continue
        yield path


def _rel(path: Path) -> str:
    return path.relative_to(REPO_ROOT).as_posix()


class ForbiddenArtifactContracts(unittest.TestCase):
    """No private-origin artifact may appear anywhere in the repository."""

    def test_no_private_origin_artifacts(self) -> None:
        violations: list[str] = []
        patterns = [re.compile(p, re.IGNORECASE) for p in FORBIDDEN_EVERYWHERE]
        for path in _iter_files():
            rel = _rel(path)
            text = path.read_text(encoding="utf-8", errors="replace")
            for pattern in patterns:
                for match in pattern.finditer(text):
                    line = text.count("\n", 0, match.start()) + 1
                    violations.append(
                        f"{rel}:{line}: forbidden pattern {pattern.pattern!r}"
                    )
        self.assertEqual(
            violations, [],
            "Private-origin artifacts found:\n" + "\n".join(violations),
        )

    def test_panel_screenshots_match_reviewed_synthetic_examples(self) -> None:
        # Review visible content and PNG chunks before changing these hashes.
        folder = REPO_ROOT / "docs" / "screenshots"
        reviewed = {
            "activity.png":
                "43b5b4cbe220b5b350366768dcf875a68ac2a064837598ccf6b26dd26a8bc0e2",
            "composite-wizard.png":
                "60836c50108768c0301172fb4902dcb21c5451f3b049c7868a660e7694495ae6",
            "device-card.png":
                "e780092654d91a93b166e78af76725a274d4016e2b1344e14c139f9405deef39",
            "device-filter.png":
                "e32a61a7aaf9b14da3d7a622d79599d2a187a7dc77f62e244eaff36d31b5d01b",
            "first-use.png":
                "5ca104c2f2d94282e62071ea2307e880eb1c6dcec8e5c5a712d9d5f48c6f6233",
            "light-status.png":
                "69f60e88d8f51f4b25156aeac2da5d89280808deb25d5395eff593c64bd97316",
            "local-mode.png":
                "12858fd6e70228208bbe71cb67350d4431689864498737311421859cbea1ab1d",
            "room-move.png":
                "6ea1ea4eaafa57e9f06d338f8fcbcfcf8bc03168a5f5fff9fd4654b7e76efd99",
            "room-review.png":
                "9865cdcd56d3d3f3d869cbfbd463fdb129adebaeddf0a495c3368b437b518df2",
            "room-simulation.png":
                "9596eb44076b7b96b2f189976e128dbb97af4b547758f0e7bfc42b081f12a464",
            "tool-index.png":
                "064306f75816b732c594b3a13545f8ff3d7a835a8f1189fab10077f091c3b588",
        }
        self.assertEqual({p.name for p in folder.iterdir()}, set(reviewed))
        readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        manual = (REPO_ROOT / "docs/MANUALE_UTENTE_IT.md").read_text(encoding="utf-8")
        self.assertCountEqual(re.findall(r"!\[[^\]]+\]\(screenshots/([^)]+)\)", manual), reviewed.keys())
        for name, digest in reviewed.items():
            path = folder / name
            self.assertFalse(path.is_symlink())
            data = path.read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(), digest, name)
            self.assertTrue(data.startswith(b"\x89PNG\r\n\x1a\n"), name)
            # Do not publish text, location, timestamps or embedded profiles.
            offset = 8
            chunks = []
            while offset < len(data):
                length = int.from_bytes(data[offset:offset + 4], "big")
                end = offset + 8 + length
                self.assertLessEqual(end + 4, len(data), name)
                self.assertEqual(zlib.crc32(data[offset + 4:end]), int.from_bytes(data[end:end + 4], "big"))
                chunks.append(data[offset + 4:offset + 8])
                offset = end + 4
            self.assertEqual(chunks[:1], [b"IHDR"])
            self.assertEqual(set(chunks[1:-1]), {b"IDAT"})
            self.assertEqual(chunks[-1:], [b"IEND"])
            self.assertIn(f"](docs/screenshots/{name})", readme)

    def test_profanity_only_in_migration_context(self) -> None:
        violations: list[str] = []
        allowed_self = _rel(Path(__file__))
        for path in _iter_files():
            rel = _rel(path)
            if rel == allowed_self:  # this file defines the patterns
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            if rel == "HISTORY.md":
                # Only the single quoted prototype name in the origin story.
                text = text.replace("**FUCK ALEXA**", "", 1)
            if rel in PROFANITY_ALLOWED_FILES:
                # Even here, only the legacy domain identifier is tolerated.
                text = LEGACY_DOMAIN.sub("", text)
            for match in PROFANITY.finditer(text):
                line = text.count("\n", 0, match.start()) + 1
                violations.append(
                    f"{rel}:~{line}: profanity outside migration context"
                )
        self.assertEqual(
            violations, [],
            "Profanity outside allowed migration context:\n"
            + "\n".join(violations),
        )

    def test_entity_ids_only_in_test_scope(self) -> None:
        violations: list[str] = []
        for path in _iter_files():
            rel = _rel(path)
            if SYNTHETIC_TEST_FILE.fullmatch(rel):
                continue
            if rel == _rel(Path(__file__)):
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            for match in ENTITY_ID.finditer(text):
                token = match.group(0)
                if ENTITY_ID_ALLOWED.match(token):
                    continue
                if (
                    rel == "custom_components/alexa_surface_manager/services.yaml"
                    and token in ENTITY_ID_EXAMPLE_ALLOWLIST
                ):
                    continue
                if token in ENTITY_ID_DOC_EXAMPLE_ALLOWLIST.get(rel, ()):
                    continue
                line = text.count("\n", 0, match.start()) + 1
                violations.append(f"{rel}:{line}: unreviewed entity identifier")
        self.assertEqual(
            violations, [],
            "Concrete HA entity ids outside test scope:\n"
            + "\n".join(violations),
        )


class RepositoryShapeContracts(unittest.TestCase):
    """The standalone layout keeps its portability guarantees."""

    def test_no_runtime_policy_or_report_files_tracked(self) -> None:
        for forbidden in (
            REPO_ROOT / "alexa_surface_manager",          # runtime output/policy dir
            REPO_ROOT / ".storage",
            REPO_ROOT / "secrets.yaml",
            REPO_ROOT / "secrets",
        ):
            self.assertFalse(
                forbidden.exists(),
                f"private runtime path must not exist in repo: {forbidden.name}",
            )

    def test_manifest_has_release_metadata(self) -> None:
        import json

        manifest = json.loads(
            (REPO_ROOT / "custom_components/alexa_surface_manager/manifest.json")
            .read_text(encoding="utf-8")
        )
        self.assertTrue(manifest.get("codeowners"))
        for key in ("documentation", "issue_tracker"):
            self.assertRegex(manifest[key], r"^https://github\.com/[\w-]+/[\w-]+(?:/issues)?$")
            self.assertNotIn("github.com/local", manifest[key])

    def test_current_guides_match_the_packaged_version(self) -> None:
        component = REPO_ROOT / "custom_components" / "alexa_surface_manager"
        version = json.loads((component / "manifest.json").read_text(encoding="utf-8"))["version"]
        release_notes = f"docs/RELEASE_NOTES_{version}.md"
        for path in (
            "README.md", "MIGRATION.md", release_notes,
            "docs/MANUALE_UTENTE_IT.md", "docs/RIFERIMENTO_SERVIZI_IT.md",
            "docs/USO_QUOTIDIANO_IT.md", "docs/INSTALLATION_CONTRACT.md",
        ):
            with self.subTest(path=path):
                text = (REPO_ROOT / path).read_text(encoding="utf-8")
                self.assertIn(version, text)
                if path == "README.md":
                    self.assertIn(f"]({release_notes})", text)
        for directory in (component, REPO_ROOT):
            changelog = (directory / "CHANGELOG.md").read_text(encoding="utf-8")
            self.assertEqual(re.search(r"^## (\S+)", changelog, re.M)[1], version)

    def test_reviewed_pdfs_only(self) -> None:
        # A change in the source should prompt a new rendering and a PDF review.
        sources = {
            "MANUALE_UTENTE_IT.md": "593cfb0d3e6d20482f6d14a730b7379981e51f034a6c8246acd18e6e460134f6",
            "RIFERIMENTO_SERVIZI_IT.md": "6f401033c80ad76c403011540adca5b54eba9437dd881b26c46b02e20422476e",
        }
        for name, digest in sources.items():
            text = (REPO_ROOT / "docs" / name).read_text(encoding="utf-8")
            self.assertEqual(hashlib.sha256(text.encode("utf-8")).hexdigest(), digest, name)
        # Simple binary scanning misses compressed objects and annotations.
        # Inspect text, metadata, actions and link destinations before updating
        # these digests. A reviewed document must never change silently.
        reviewed = {
            "docs/pdf/Manuale_Utente_Alexa_Surface_Manager_IT.pdf":
                "d4aac08a0a37ba8299fde7bfeb5b8676331ee61748db267bf4dda5475cc677e5",
            "docs/pdf/Riferimento_Servizi_Alexa_Surface_Manager_IT.pdf":
                "2676d4ca9ff015755169c8f8a7402ab152bd622d6e98b7127d6df1645423f733",
        }
        paths = {_rel(p) for p in REPO_ROOT.rglob("*")
                 if p.is_file() and p.suffix.lower() == ".pdf"
                 and not SKIP_DIRS.intersection(p.relative_to(REPO_ROOT).parts)}
        self.assertEqual(paths, set(reviewed))
        for rel, digest in reviewed.items():
            data = (REPO_ROOT / rel).read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(), digest, rel)
            for marker in (b"file:", b"/users/", b"/creator ", b"/producer ",
                           b"/javascript", b"/launch", b"/embeddedfile"):
                self.assertFalse(marker in data.lower(), rel)
            links = re.findall(rb"/URI\s*\(([^)]+)\)", data)
            self.assertEqual(len(links), 8 if "Riferimento_" in rel else 4)
            expected = {"docs/VERIFICA_PANNELLO_IT.md", "docs/MATRICE_COMANDI_IT.md"}
            if "Riferimento_" in rel:
                expected.update({"docs/MANUALE_UTENTE_IT.md", "docs/INSTALLATION_CONTRACT.md", "MIGRATION.md"})
            else:
                expected.update({
                    "docs/RIFERIMENTO_SERVIZI_IT.md",
                    "docs/USO_QUOTIDIANO_IT.md#rinominare-o-spostare-un-dispositivo",
                })
            self.assertEqual({url.decode("ascii").split("/blob/main/")[-1] for url in links}, expected)
            for link in links:
                prefix = b"https://github.com/zampix1/alexa-surface-manager/blob/main/"
                self.assertTrue(link.startswith(prefix))
                path, _, fragment = link[len(prefix):].decode("ascii").partition("#")
                target = (REPO_ROOT / path).resolve()
                self.assertTrue(target.is_relative_to(REPO_ROOT) and target.is_file())
                if fragment:
                    heading = "## Rinominare o spostare un dispositivo"
                    self.assertIn(heading, target.read_text(encoding="utf-8").splitlines())

    def test_generic_privacy_rules_detect_synthetic_inputs(self) -> None:
        samples = [
            ".".join(("192", "168", "99", "123")),
            ".".join(("10", "0", "1", "3")),
            ".".join(("172", "31", "99", "1")),
            "D:" + "/Users/" + "sample/Documents/config",
            "file:" + "///Users/" + "sample/project",
            "demo" + ".home.arpa",
            "Authorization:" + " Bearer " + "x" * 24,
        ]
        for sample in samples:
            self.assertTrue(any(re.search(p, sample, re.I) for p in FORBIDDEN_EVERYWHERE))


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
