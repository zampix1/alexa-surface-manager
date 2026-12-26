"""Portable controls for the public tree, including this test module.

Keep deployment-specific checks in the private release process. Synthetic
examples are scoped to the entity-name rule. Review PDF revisions separately.
"""

from __future__ import annotations

import hashlib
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
                "c141f9aacb52de430404732799ecae8a221fbff231e8847408d9aff461fb068b",
            "composite-wizard.png":
                "890e59ea917b002078abbc024368350c9a8b0135a402d8b5e1946186ab87acdf",
            "device-card.png":
                "2e068ed33c6e514d4fcdfeeb368903892668a2a4552612b8282435646365a7be",
            "first-use.png":
                "a41b560549aa0e8b4244a92287cc07e7a0d554013a5568e5e46957dfc42f1ca1",
            "light-status.png":
                "be8eb9488417c12ca43258b57364ec4e7f7f416ccbe548089f0dfbf73f022dec",
            "room-move.png":
                "85c23c20baf270f6060cb68256d5eda4683d26a41ee62f9bc869f162e31836c8",
            "room-review.png":
                "947e274c361b58400d1a123b06fe0aba8cfffaedca4aa17cae898e50af8d9d8c",
            "room-simulation.png":
                "649b8a7c3e191a303a4bea4361b45283ec4e650a7a90e29cd41a80e9e3d582ae",
            "tool-index.png":
                "ea1a8ad43570dea21d369cf3f00ed33a1a8e4fef9a6db3ed578582d16468fdbe",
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

    def test_reviewed_pdfs_only(self) -> None:
        # A change in the source should prompt a new rendering and a PDF review.
        sources = {
            "MANUALE_UTENTE_IT.md": "8f12cde2e8cf49383ccf66de4e2cc0ef816ece46bc965bda4231b074b0eabadc",
            "RIFERIMENTO_SERVIZI_IT.md": "cd2210fdb150d2e0487b0b3b20e03d73afe81d20f270dac1097bb7829320bff4",
        }
        for name, digest in sources.items():
            text = (REPO_ROOT / "docs" / name).read_text(encoding="utf-8")
            self.assertEqual(hashlib.sha256(text.encode("utf-8")).hexdigest(), digest, name)
        # Simple binary scanning misses compressed objects and annotations.
        # Inspect text, metadata, actions and link destinations before updating
        # these digests. A reviewed document must never change silently.
        reviewed = {
            "docs/pdf/Manuale_Utente_Alexa_Surface_Manager_IT.pdf":
                "f48f1c3331f7f52c1f0c361d9d740eeef843a3bd18a352adfb87c665d2f3ee6e",
            "docs/pdf/Riferimento_Servizi_Alexa_Surface_Manager_IT.pdf":
                "f9f6ea004e9b0751175c04af0b6650f7b9de89d65ba6acfa4661e61c016d1ff8",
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
