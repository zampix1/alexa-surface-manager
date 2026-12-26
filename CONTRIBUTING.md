# Contributing

Start with the [validation notes](docs/AI_HANDOFF.md) and
[installation contract](docs/INSTALLATION_CONTRACT.md).

## Ground rules

- **Use synthetic data.** Keep real hostnames, addresses, tokens, cookies,
  account identifiers, endpoint IDs, device and room names out of the
  repository. Review PDFs, links, screenshots, commit metadata and attachments
  too. Automated privacy checks cannot detect every disclosure.
- Synthetic Home Assistant entity IDs belong in
  `tests/integration/`. The portability tests
  also cover reviewed examples in service hints and specific documentation.
  Do not broaden exceptions to admit real installation data.
- **Preserve contracts.** Keep the `alexa_surface_manager` domain, the 60
  registered services and their schemas, config-entry data and options,
  report formats and panel routes stable. Discuss behavior changes with the
  maintainer before implementation. See the [domain decision](docs/DOMAIN_MIGRATION_DECISION.md).
- **Preserve review and execution checks.** Keep dry runs and human review
  before execution. Preserve each action's `execute` and `confirm`
  requirements. Some direct services only accept `execute`. Setup, unload
  and removal must never change Alexa state.
- Mock cloud clients and device commands in tests. Distinguish offline
  test results, deployment and observations of actual Alexa behavior.

## Development setup

Use Git, Python 3.12 or later and Node.js. The test suite uses Home Assistant
stubs and synthetic fixtures. Activate a virtual environment before installing
the test dependencies.

```sh
python -m venv .venv
# POSIX
. .venv/bin/activate
# In PowerShell, use .\.venv\Scripts\Activate.ps1 for activation instead.
python -m pip install -r requirements_test.txt
```

## Checks that must pass

From the repository root, run the integration and repository suites,
compilation, panel syntax and whitespace checks.

```sh
python -m unittest discover -s tests/integration -v
python -m unittest discover -s tests -v
python -m compileall -q custom_components/alexa_surface_manager tests scripts
python scripts/check_panel_js.py
git diff --check
git diff --cached --check
git diff --check origin/main...HEAD
```

The repository tests cover portability, privacy and deterministic packaging.
Check all tracked files, Git author metadata and the ZIP before distribution.
Keep any site-specific patterns in a separate private check. For revised PDFs
inspect every rendered page, links, actions, embedded files, text and
metadata before updating the reviewed hashes in
`tests/test_portability_contracts.py`. Each guide has a source digest
(UTF-8 with LF line endings) and a PDF digest. Capture panel screenshots
with synthetic fixtures only. Review each image visually and keep PNGs
free of ancillary metadata. Link every screenshot from both the README
and the illustrated user manual. The service tests check the reference
examples with the registered schemas without invoking their handlers.

The last command checks commits on your branch against the merge base
with the fetched `origin/main`. On GitHub, Tests compares the previous
branch tip with the pushed commit, or the pull request base with the
tested merge result. It also checks for edits made during the run.
Review the Tests, Hassfest and HACS logs for warnings on the exact
revision before tagging. HACS validation requires a public repository.

When testing with a temporary Core, use a separate config directory,
a loopback port and a clean process environment. Check that the test
HTTP server has no Supervisor socket configured. Inheriting
`SUPERVISOR_CORE_API_SOCKET` can interrupt the running instance when
the test exits. See the [lab checks](docs/MATRICE_SERVIZI_14A_IT.md#isolamento-dei-test).

To build a local ZIP from tracked integration files, run
`python scripts/build_release_zip.py`. Check the archive contents before
distribution. A local build does not publish a release.

## Versioning

Compare the manual ZIP against the **exact commit** the Marketplace
will download. Build from a clean checkout of that revision. Run
`python scripts/build_release_zip.py dist/asm.zip` followed by
`python scripts/check_release_zip.py HEAD dist/asm.zip`. For an existing
local tag, replace `HEAD` with the tag and pass its release ZIP.
The check compares file paths and SHA-256 digests with `git archive`.
It reports missing, extra and changed files even when both manifests
have the same version. The check runs locally and in the test workflow.
Use a new version for a release so that the update entity can offer it.

During the beta, setup flows and internal contracts may change. Read the
[changelog](CHANGELOG.md) before upgrading. Breaking public service changes
during `0.x` require a minor version bump and an explicit changelog entry.
Installations using a legacy domain must follow the [migration guide](MIGRATION.md).
Keep domain migrations out of ordinary releases.

The published `0.1.0-beta.3` tag points to `0a70661`. Preserve the tagged
files. For a new release, update the version and review the release notes
before tagging. Verify the uploaded files through an anonymous download.

## Pull requests

- Keep diffs focused and avoid unrelated reformatting.
- Add regression tests for behavior changes and failure cases. Keep existing
  coverage intact.
- Fill in the pull request checklist and report results, skips and any
  remaining verification limits.
