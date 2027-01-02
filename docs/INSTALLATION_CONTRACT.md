# Installation contract

Sections 1–4 and 6–7 describe **[0.2.0](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.2.0)** unless a version
is named. The Marketplace results below identify the version tested
in each run. Read the [release notes](RELEASE_NOTES_0.2.0.md) and follow
the [migration guide](../MIGRATION.md) for your starting version.

### Published 0.2.0

The [public download checks](AI_HANDOFF.md#phase-26t--public-release)
matched all 54 files in the installation ZIP to the 0.2.0 tag.
Check the download against [SHA256SUMS.txt](https://github.com/zampix1/alexa-surface-manager/releases/download/0.2.0/SHA256SUMS.txt).
The [stable Marketplace tests](AI_HANDOFF.md#phase-26u--stable-marketplace)
on Core 2026.12.2 used the custom repository with pre-releases off.
Marketplace selected 0.2.0 by default on a clean installation and
offered it to both 0.1.0 and 0.2.0-beta.1. All three installations
matched the public package after restart. The
[default catalog submission](https://github.com/hacs/default/pull/16458)
is under review. For a first installation, follow the
[custom repository steps](#marketplace). Existing users can update
without adding the repository again.

### Published 0.2.0-beta.1

The [Marketplace checks](AI_HANDOFF.md#phase-26r--marketplace) on HA OS
18.4 and Core 2026.12.2 covered a fresh [beta installation](../README.md#beta-installation)
without Alexa Media Player (AMP) and an upgrade from 0.1.0. In a separate
test, upgrading a linked development build to the beta preserved its ASM
registration.

### Earlier sidebar check

On HA OS with Core 2026.12.2, an administrator opened the sidebar after
a Core restart, checked an existing ASM Amazon registration and read a
fresh catalog with AMP 5.27.2 also loaded. The device filter checks the
current HA installation. An entity published by a different installation
can be missing locally and still be valid in Alexa. See the
[panel checks](VERIFICA_PANNELLO_IT.md#fase-26n--pannello-su-home-assistant-os)
for the scope of the preview and access tests.

The [illustrated manual](MANUALE_UTENTE_IT.md) shows the 0.2.0 panel
with synthetic data.

### Published 0.1.0

[0.1.0](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.1.0)
was the first regular release, prepared from `0.1.0-beta.3`. It requires
Alexa Media Player (AMP). See the [tagged installation contract](https://github.com/zampix1/alexa-surface-manager/blob/0.1.0/docs/INSTALLATION_CONTRACT.md)
for those instructions. The [download check](AI_HANDOFF.md#phase-25c--public-release)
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
| Home Assistant with config-entry and custom-panel support. The minimum supported version remains unknown. | Uses `async_forward_entry_setups`, config entries, HTTP views, sidebar panels. | Old HA cores fail at setup with an HA import/attribute error. Not supported. |
| `alexapy>=1.40.0,<1.43.0` | Core installs the dependency declared by ASM. AMP is optional and uses its own sign-in. | A conflicting requirement can prevent startup. Check [AMP compatibility](../MIGRATION.md#upgrading-from-010) before updating. |
| **Amazon sign-in for cloud actions** | ASM uses its own registration for one account. | Local setup and saved reports remain available. Link through ASM before querying or changing Alexa. |
| **Administrator HA account** | Adding the config entry (HA core), sidebar visibility, data and action endpoints require an administrator. The sidebar loads static HTML and a JavaScript module without authentication. Only the sidebar supplies the current HA request method. User service calls require an active administrator. HA internal calls with a context and no user ID remain possible. Review a dry run before applying changes. | The sidebar is hidden for standard users. Protected data and actions reject anonymous and non-admin requests (`test_panel_admin_gate`). |

## 2. Installation

1. Back up your configuration, reports and policies.
   Use [Marketplace](#marketplace) or the
   [manual ZIP procedure](../README.md#installing-020). Restart HA and
   verify the running version.
2. For a new installation, select **Settings → Devices & services →
   Add integration → Alexa Surface Manager**. Only one entry is supported.
   For an [upgrade](../MIGRATION.md#start-020), keep the existing entry.
   A 0.1.0 entry starts in local mode. If the beta was linked, skip to
   step 5 and check the household before considering a new sign-in.
3. For local use, select **Local only** at setup and skip to step 5.
   To link Amazon on an existing entry, choose **Reconfigure**. Select the
   Amazon site for your account and open the sign-in link in a new tab.
   Enter passwords and codes only on Amazon.
   For an Italian Alexa account, select **amazon.it**. The browser sign-in
   and return address use **www.amazon.com** in Italian. The Alexa catalog
   stays on **amazon.it**. Keep the same marketplace and account on renewal.
4. Copy the entire final address, including the query string, from the
   browser into the masked field in ASM. Check the exact address prefix
   displayed by ASM. After sign-in, a blank page or “Page Not Found” with
   an Amazon dog can still carry the authorization code. Copy the full
   address only when it starts with the expected `/ap/maplanding?` URL.
   An `/ap/register` page with `/ap/maplanding` inside its query is still
   an intermediate step. Never share the address in a chat or screenshot.
   After a failed attempt or ten-minute timeout, use the new link in ASM.
5. Under **Configure → Advanced**, review your report folder and room
   mappings. If linked, run `check_alexa_session`, then `refresh_inventory`.
   Confirm the devices belong to the intended household before making changes.

Local setup registers the panel, HTTP views, 60 services and two diagnostic
platforms. Signing in registers ASM as a device with Amazon. Initial setup
does not publish Home Assistant entities or change room memberships.

An enabled config entry takes precedence over an explicit legacy
`alexa_surface_manager:` declaration in `configuration.yaml`. A single set of
platforms stays active. YAML can resume after the last enabled entry is
removed or disabled. YAML alone cannot authorize Amazon access. Loading the component without a YAML declaration does
not create a fallback configuration.

### Marketplace

On Core 2026.11 and later, use the [built-in successor to HACS](https://www.hacs.xyz/docs/marketplace/).
Back up Home Assistant first. Marketplace and the manual installer
write to the same directory. Use one method for future updates.

1. If ASM already appears in Marketplace, open its repository. Otherwise
   select **Settings → Marketplace → Add from link**. Connect GitHub using
   the [Home Assistant device flow](https://www.home-assistant.io/integrations/marketplace/#connecting-github).
   Paste `https://github.com/zampix1/alexa-surface-manager`.
   The detected category should be **Integration**.
2. Turn **Pre-releases included** off for ASM. Select
   `0.2.0` for a new installation. Use **Menu → Install another version**
   if needed. For an upgrade from `0.1.0` or `0.2.0-beta.1`, open
   **Settings → Updates**. Proceed only if the target is `0.2.0`.
3. Restart Home Assistant. Marketplace can show the new version while
   Core still runs the previous one. Check the version after restart.
4. Continue from [installation step 2](#2-installation). Add ASM only
   for a new installation.

For earlier versions, see [0.1.0 with AMP](../README.md#marketplace-hacs)
or [0.2.0-beta.1](../README.md#beta-installation). In the
[beta test](AI_HANDOFF.md#phase-26r--marketplace), a fresh install without
an explicit version downloaded 0.1.0 despite the beta offer.

If the update is missing, check the published versions and refresh the
existing repository's information. Search for **Alexa Surface Manager**
under **Integrations** with category filters cleared. On Core 2026.12.2
the repository added by link had type `integration` and an empty category
list, even after refresh. There is no need to remove and add ASM again.

The [lab record](MATRICE_SERVIZI_14A_IT.md#fase-18a) covers a repository
revision installed into an empty component directory, an update to the
first published prerelease and preservation of an existing ASM entry.
The Marketplace extracts the component directory from the source archive.
The original `0.1.0-beta.1` tag includes synthetic tests absent from the manual ZIP.
From `0.1.0-beta.2` onward the source archive keeps tests outside the component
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
| `alexa.yaml` | Read-only audit and proposed line changes for HA Smart Home exposure. | Skip the optional check. The file is never created by ASM. |
| Existing Smart Home skill | Publishes entities to Alexa through your normal setup. | Inventory analysis still works. ASM cannot adopt entities for you. |
| `alexa_surface_manager/ignore.yaml` | Exclusions for audits. | A confirmed `apply_policy` can create the file. |
| `alexa_surface_manager/semantic_devices.yaml` | Device policies and composite-light bindings. | Missing bindings prevent light control. A confirmed `apply_semantic_policy` can create the policy. |
| Native bridge previews | Dry-run planning tools. | No effect on other actions. |

Both policy paths are relative to `<config>`. Changing `output_dir` only
changes the report location. With an old custom folder, compare your files
and confirm the review in **Configure** before saving policies or using
the controller. Report deletion is available only under
`alexa_surface_manager/`. Other report directories allow a preview.
Alternate policy targets and linked policy
files are rejected. For `alexa.yaml` and `configuration.yaml`, review
the proposed changes, make a manual backup and edit the file yourself.
Check Home Assistant configuration before restarting. A queued physical
plan containing a manual mapping change cannot execute. Regenerate
the remaining actions after making and verifying the edit.

### Composite lights

ASM checks the configured bulb in the HA entity registry, uses regular
light and relay actions and waits for state reports. Existing bindings
without `ha_state_platform` still require a registered Matter bulb.
Bindings with an explicit platform must match it. Neither path reads
Matter attributes directly. After power returns, the bulb must report
after the relay transition. A successful command requires a newer HA
report matching the requested values. HA feedback can be optimistic.
If confirmation times out, check the relay and actual bulb before retrying.
The relay can remain on. No command is resent automatically.

- A Matter bulb has up to 120 seconds to rejoin, including 2.5 seconds
  of stable availability. Other platforms retain the 25-second limit.
  The controller checks the state held by HA. It never forces a refresh.
- Normally feedback must arrive within six seconds. If a reconnecting
  Matter bulb stays silent after the action, the first usable update can
  use the remaining startup time. Once it arrives, partial values have
  up to six seconds to settle. The request fails if the relay cycles.
- For a transition from white to saturated color, a Matter bulb supporting
  HS and XY may receive a single XY action if HA can convert it back within
  tolerance. Validation uses the original request, including brightness.
- A later validated action on the same pair supersedes an earlier request
  even if configuration reads finish in reverse order. A repeated shutdown
  with power already off checks the relay alone and reports `power_only_off`.
  This does not confirm the state of a disconnected bulb.
- The master switch reflects relay power. New controller templates leave brightness
  unknown if the bulb has no reading. For older templates review the
  generated `level` line and remove the `int(255)` fallback manually.
  Keep the entity IDs and unique ID. ASM does not edit existing templates.

## 4. Expected failure behavior and recovery

**A. Setup fails.** Verify that the installation contains one complete
component directory. Check Home Assistant's dependency errors, especially
incompatible library versions when AMP is also installed. Do not copy
another integration's packages, credentials or session files.

**B. Local use or expired sign-in.** To link Amazon or renew an expired
registration, open **Settings → Devices & services → Alexa Surface Manager →
Reconfigure**. For renewal, use the same Amazon site and account.
Sign in and run `check_alexa_session` again. AMP sign-in and the old
0.1.0 account selector cannot authorize ASM. Keep the return URL and
any logs containing it private.

**C. After linking.** Use one account. Check the session status in the
panel and request a fresh inventory. Old reports can still refer to a
previous household. Review new previews before confirming any operation.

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
write. Choose a private directory under `<config>`. ASM rejects `www` and
its subfolders, links, parent traversal and paths outside `<config>`.
Change old public destinations in **Configure** and move old reports
manually (`test_report_write_containment`,
`test_r1b_install_lifecycle`).

**F. Throttling / transient Alexa errors.** Read-only calls retry a bounded
number of times and raise sanitized errors; HTTP 429 is surfaced as throttling
and never retried or misread as an auth failure (`test_s4a5`).

## 5. Limits of published 0.1.0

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
| Local setup (entry or YAML) | Registers the panel and 60 services once. Linking Amazon separately requires network access. |
| Save changed options | HA reloads the entry automatically. Reports use the new directory, the area map is refreshed and prior previews expire. No manual restart is needed. |
| Reload / restart | Keep entity unique IDs stable. Reuse HTTP routes for the lifetime of the HA HTTP server. Do not duplicate service handlers or listeners. |
| Diagnostics | Publish valid status values and nonnegative counts per source. A valid zero remains visible. Missing inputs remain unavailable. Local paths and detailed report fields are restricted to the admin data API. Previously recorded states remain in HA history. |
| Failed platform unload | Keep the current runtime and registrations intact. After a successful unload, outstanding work cannot initiate another cloud or light command. |
| Last configuration removed or disabled | Detach the coordinator, 60 services and sidebar. The retained handlers refuse requests, including the static HTML and JavaScript module. An authenticated administrator gets HTTP 404. Re-adding ASM activates the routes without a restart. |
| Explicit legacy YAML still present | Local YAML configuration resumes when the last enabled entry is removed or disabled. |
| Files and cloud state | Removal preserves reports, policies, `alexa.yaml` and device inventory. ASM requests revocation of its own registration when removing a linked entry. Reloading preserves the registration. See [cleanup warnings](../SUPPORT.md#removing-or-replacing-a-sign-in) if Amazon does not confirm revocation. |

The lifecycle suite exercises fallback and unload failures with synthetic
settings. Earlier instance tests covered entry-only disable, re-enable,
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
- Protect backups as credentials. The linked ASM entry contains an Amazon
  refresh token. Restoring a backup cannot restore a revoked registration.
