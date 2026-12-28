# Installation contract

This guide covers [0.1.0](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.1.0),
the first regular release prepared from `0.1.0-beta.3`. Keep your existing
entry and light templates. The [download check](AI_HANDOFF.md#phase-25c--public-release)
verified the package against the public tag. In the [0.1.0 installation
tests](MATRICE_SERVIZI_14A_IT.md#fase-25d) on Core 2026.12.2, Marketplace
selected the regular release for a clean install and the upgrade from
beta.3 with prereleases disabled. Both used the custom repository.

### Earlier beta tests

The [22B trial](MATRICE_SERVIZI_14A_IT.md#fase-22b)
used an earlier development revision. The [24B trial](MATRICE_SERVIZI_14A_IT.md#fase-24b)
verified a fresh installation and an upgrade from the published beta.2
with the integrated Marketplace on Core 2026.12.2. A local test catalog
served the corrected beta.3 candidate. The [24C rerun](MATRICE_SERVIZI_14A_IT.md#fase-24c)
covered the revised panel, including rollback of a damaged update.
The [24D package](AI_HANDOFF.md#phase-24d--github-validation) adds the
`other_ecosystems` category to that build's manifest. Its ZIP has a new
digest. The [24E verification](AI_HANDOFF.md#phase-24e--public-prerelease)
compared the published installation ZIP with the public tag. In the
[24F trial](MATRICE_SERVIZI_14A_IT.md#fase-24f) the integrated Marketplace
offered beta.3 on the published beta.2 and installed it from GitHub.
All 54 installed files matched that ZIP.
See the [domain decision](DOMAIN_MIGRATION_DECISION.md) for upgrade context.

## 1. Required

| Requirement | Why | Failure behavior if missing |
|---|---|---|
| Home Assistant with config-entry and custom-panel support. Manual installation verified on HAOS 18.4 and Core 2026.12.2. The minimum supported version remains unknown. | Uses `async_forward_entry_setups`, config entries, HTTP views, sidebar panels. | Old HA cores fail at setup with an HA import/attribute error. Not supported. |
| **Alexa Media Player (AMP)** custom integration installed | `manifest.json` declares `alexa_media` as a dependency; the `alexapy` library arrives via AMP's requirements. | HA refuses to set up Alexa Surface Manager (dependency resolution error, config flow unavailable). No crash loop. |
| **AMP signed in for Alexa access** | ASM uses the session managed by AMP. You can install and configure ASM before signing in. | With no account configured, leave the account field empty. Connect AMP before requesting Alexa data or changes. See section 4B. |
| **Administrator HA account** | Adding the config entry (HA core), sidebar visibility, data and action endpoints require an administrator. The iframe loads static HTML without authentication. User service calls require an active administrator. HA internal calls with a context and no user ID remain possible. Review a dry run before applying changes. | Non-admin panel/API requests are rejected with 401 (`test_panel_admin_gate`). |

## 2. Installation

The manifest declares `alexa` and `matter` as optional integrations
through `after_dependencies`. A configured Alexa Smart Home connection
is used for targeted adoption. Only direct Matter verification requires
a registered Matter light. Neither is required to read inventory through AMP.
The optional HA state controller requires an explicit `ha_state_platform`
binding and a matching registered bulb. Its feedback comes from HA
reports and can be optimistic. A missing binding never enables this mode.

1. Install **Alexa Media Player**. You can sign in later.
2. Choose the [Marketplace](#marketplace) or copy `custom_components/alexa_surface_manager/` from the release ZIP into `<config>/custom_components/`.
3. Restart Home Assistant.
4. Settings → Devices & Services → Add integration → **Alexa Surface Manager**.
   All fields are optional:
   - Leave `account` empty for local setup without an account or automatic
     selection of a single enabled AMP account (see section 4C).
   - `output_dir` defaults to `alexa_surface_manager` under `<config>`.
   - `room_name_map` accepts a JSON object. The form also
     offers editable rows under **Advanced**.
5. Setup registers the sidebar panel, HTTP views, 60 services and two
   diagnostic entity platforms. It leaves Alexa untouched and creates
   no ASM report directory (`test_r1b_install_lifecycle`).

Only one config entry is allowed (single-instance guard, `test_s4b3b_import_flow`).

An enabled config entry takes precedence over an explicit legacy
`alexa_surface_manager:` declaration in `configuration.yaml`. A single set of
platforms stays active. YAML can resume after the last enabled entry is
removed or disabled. Loading the component without a YAML declaration does
not create a fallback configuration.

### Marketplace

On Core 2026.11 and later, use the [built-in successor to HACS](https://www.hacs.xyz/docs/marketplace/).
Back up Home Assistant first. The Marketplace and the manual installer
write to the same directory. Use one method for future updates.

1. Select **Settings → Marketplace → Add from link**. Connect GitHub using
   the [Home Assistant device flow](https://www.home-assistant.io/integrations/marketplace/#connecting-github).
   Paste `https://github.com/zampix1/alexa-surface-manager`.
   The detected category should be **Integration**.
2. Select **Alexa Surface Manager**. Leave **Pre-releases included**
   off for regular releases. Look for `0.1.0`. If a short commit ID
   appears, use **Menu → Install another version** and confirm only
   the desired release tag.
3. After installation, restart when requested. Add the configuration entry
   only if it does not exist. Open **Settings → Updates** or the repository page
   to update. The update dialog shows the current and target versions.
4. Restart Home Assistant after the update. In the beta.3 upgrade,
   Marketplace already showed 0.1.0 as installed while Core was still
   running beta.3. Both versions have the same panel. After restart,
   check the installed version, reopen ASM and refresh the inventory in
   **Casa**.

If the update is missing, check the published versions and refresh the
existing repository's information. Search for **Alexa Surface Manager**
under **Integrations** with category filters cleared. On Core 2026.12.2
the repository added by link had type `integration` and an empty category
list, even after refresh. There is no need to remove and add ASM again.

The [lab record](MATRICE_SERVIZI_14A_IT.md#fase-18a) covers a repository
revision installed into an empty component directory, an update to the
first published prerelease and preservation of an existing ASM entry.
The Marketplace extracts the component directory from the source archive.
The beta.1 tag therefore includes synthetic tests absent from the manual ZIP.
From beta.2 onward the source archive keeps tests outside the component
directory. Both installation methods use the same set of runtime files.

### Identifying an upgrade

The published beta.2 has 53 files. The [22B check](MATRICE_SERVIZI_14A_IT.md#fase-22b)
used 54 files from `c07f649`, including `translations/it.json`. Both
manifests in that comparison say `0.1.0-beta.2`. The published 54-file
[beta.3](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.1.0-beta.3)
identifies itself as `0.1.0-beta.3`. Version `0.1.0` has the same panel and
file count. Check the exact version in `manifest.json`. For development
checks pin a commit, compare the
[archive contents](../CONTRIBUTING.md#versioning) and check the served
panel after restart. A fresh browser profile opens the guided **Casa**
view on this revision. A saved classic preference still opens **Panoramica**.

After upgrading, keep the existing integration entry. Check **Configure**
for your report directory and room mappings. The two editors under
**Advanced** represent the same map. Change one editor at a time. Saving
the form preserves existing literal names, including spaces at either end.
Reports already on disk are historical. Run a fresh inventory check before
relying on them for new changes.

## 3. Optional

| Item | Role when present | When absent |
|---|---|---|
| `alexa.yaml` | Audited/edited by the YAML exposure workflow (AASKA/HAASKA-style Smart Home config). | Setup unaffected. YAML services fail with an explicit "Alexa YAML `<path>` does not exist" error. **Never created automatically.** The full analysis marks these steps `OPTIONAL_UNAVAILABLE` and still builds summaries. Invalid files are errors. Only explicit skill workflows need the file. |
| HAASKA / AASKA skill | Its endpoints appear under the `Home Assistant` manufacturer filter in reports. | Nothing blocks; unrelated functionality unaffected (no code dependency). |
| `<output_dir>/ignore.yaml` | Ignore policy consumed by audits. | Loaders report `exists: false`; created only by an explicit, confirmed `apply_policy` run. |
| `<output_dir>/semantic_devices.yaml` | Semantic device policy. | Same as above (`apply_semantic_policy`). |
| Native-bridge / report workflows | Dry-run planning tools. | Purely opt-in services. |

## 4. Expected failure behavior and recovery

**A. AMP not installed.** HA cannot resolve the `alexa_media` dependency: the
integration does not load and the config flow cannot start. No crash loop, no
half-registered panel. *Recovery:* install and configure AMP, restart HA.

**B. AMP installed but session unavailable/expired.** Setup intentionally
succeeds so the integration can recover without a reinstall. At service time
the client fails closed:

- No AMP entry → `No alexa_media config entry found`. Configure an AMP account.
- Entry without session cookies → `Alexa session unavailable: no Alexa Media
  Player session cookies were found. Re-authenticate Alexa Media Player and
  retry.` (`test_s4a4`)
- Expired/unauthorized session (HTTP 401/403 or GraphQL auth errors) →
  `Alexa session expired or unauthorized during <operation>… Re-authenticate
  Alexa Media Player and retry.` Messages carry only the operation, HTTP
  status and a boolean — never tokens, cookies or response bodies (`test_s4a4`).
- No mutation is attempted on a failed session (`test_s4a4`,
  `test_s4a3_mutation_inventory_preconditions`).

The session state is visible via the `check_alexa_session` service, the
`sensor.alexa_surface_manager_session_status` sensor and the panel header.
*Recovery:* re-login in AMP, then re-run `check_alexa_session`.

**C. Selecting an AMP entry.** To contact Alexa with `account` empty, ASM
requires exactly one enabled AMP entry and no other entries. When supplied,
the selector must match a single full email
address after trimming whitespace and ignoring case. Partial matches,
blank whitespace, missing or duplicate matches and a disabled selected
entry stop the request. Check the configured account and resolve duplicates
before retrying. Multi-account use remains outside the tested scope.

Setup and options check the
selector against local AMP entries before saving. With AMP installed but
no account configured, an empty field allows local setup. Once an account
has been configured, the empty field needs
one enabled entry and no other entries. A supplied address must match one
enabled entry exactly, ignoring case and surrounding spaces. A valid local
match does not establish that the remote session works. Check it separately.

The form suggests an address when there is a single eligible AMP account.
Change the account in **Options** or use the checkbox to clear an explicit
selection and return to automatic selection. An explicit override takes
precedence over the original setup value. Older clients that omit this
field keep their selection. The integration reloads after changes. Review
new previews before confirming any pending operation.

**D. Invalid configuration/options.** The collapsed
**Advanced** section contains the report directory, room mapping rows
and JSON. Each row pairs an HA area name with an Alexa room name. Duplicate
area rows, empty names, invalid JSON and conflicting changes to both
representations are rejected before saving. Stored keys remain
`output_dir` and `room_name_map`. Flat submissions from earlier clients
remain supported. Mixing flat settings with the section is invalid.

**First read.** Loading the panel requests local state and previous reports.
The first explicit read checks the session and requests the inventory.
After a reload, earlier reports are historical until new observations are
available. The separate comparison runs `audit_alexa_to_ha`. It can use
a single inventory. The optional change history check `diff_inventory`
needs two successful reads.

**E. Report paths.** The report directory is created only on the first report
write, always under `<config>`; parent-traversal and absolute paths outside
`<config>` are rejected (`test_report_write_containment`,
`test_r1b_install_lifecycle`).

**F. Throttling / transient Alexa errors.** Read-only calls retry a bounded
number of times and raise sanitized errors; HTTP 429 is surfaced as throttling
and never retried or misread as an auth failure (`test_s4a5`).

## 5. Unsupported in 0.1.0

- Installation without Alexa Media Player.
- Multiple Alexa accounts. The `account` selector exists and disambiguation
  errors are tested, but multi-account operation is unproven end-to-end.
- Amazon regions/marketplaces other than the one AMP is logged into on the
  test installation. Untested regions are unsupported.
- Public exposure of the HA REST API or of the panel endpoints.
- Unattended mutations. Preview and review changes first. Check each service
  schema for its execution flags. Some actions accept only `execute`, while
  others require both `execute` and `confirm`.
- Standalone HACS on older cores and a minimum HA version remain
  unverified. Changing the prerelease setting refreshed the repository
  and surfaced 0.1.0. We did not measure the delay on an idle system.

The semantic model looks for the shared Matter/Shelly package by default.
Supply the complete `package_paths` list to scan other wrappers as well.

## 6. Lifecycle contract

| Event | Behavior |
|---|---|
| Setup (entry or YAML) | Registers panel + 60 services once (idempotent flags); no network, no file writes (`test_r1b_install_lifecycle`). |
| Save changed options | HA reloads the entry automatically. Reports use the new directory, the area map is refreshed and prior previews expire. No manual restart is needed. |
| Reload / restart | Keep entity unique IDs stable. Reuse HTTP routes for the lifetime of the HA HTTP server. Do not duplicate service handlers or listeners. |
| Diagnostics | Publish valid status values and nonnegative counts per source. A valid zero remains visible. Missing inputs remain unavailable. Local paths and detailed report fields are restricted to the admin data API. Previously recorded states remain in HA history. |
| Failed platform unload | Keep the current runtime and registrations intact. |
| Last configuration removed or disabled | Detach the coordinator, 60 services and sidebar. The retained handlers refuse requests, including the static HTML. An authenticated administrator gets HTTP 404. Re-adding ASM activates the routes without a restart. |
| Explicit legacy YAML still present | Use the YAML configuration when the last enabled entry is removed or disabled. The removal hook only resumes deferred YAML. |
| Files and cloud state | Reports, policies and `alexa.yaml` survive removal. Removal makes no Alexa changes. |

The lifecycle suite exercises fallback and unload failures with synthetic
settings. The second-instance test covered entry-only disable, re-enable,
removal, re-addition and reload. See [validation notes](AI_HANDOFF.md).

### Manual cleanup after uninstall

1. Remove any legacy `alexa_surface_manager:` declaration from `configuration.yaml` and remove the integration entry in Settings → Devices & Services.
2. Delete `<config>/custom_components/alexa_surface_manager/`.
3. Optionally delete `<config>/alexa_surface_manager/` (reports + policy files). Review
   first: reports contain unmasked device/room names and stay local.
4. `alexa.yaml` belongs to your Smart Home skill setup, not to this
   integration — do not delete it unless you know you no longer need it.
5. Restart Home Assistant.

## 7. Backup expectations

- Before installing or upgrading: a standard HA backup (config directory)
  covers the integration's **local** state — it keeps none outside `<config>`.
  It does **not** undo remote Alexa discovery, endpoint/group deletion or other
  Alexa-side mutations, which a config backup cannot reverse.
- Keep both the preview and the execution report. Use the **apply report**
  containing successful reversible actions as input for `rollback_apply_report`.
  To reverse an individual queue change, prepare and review a new inverse action.
- The integration itself never touches HA backups, `.storage` (read-only
  session lookup aside) or anything outside `<config>`.
