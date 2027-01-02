# Release validation record

## Phase 26

**[0.2.0 stable](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.2.0)** · [Release verification](#phase-26t--public-release) · [Upgrade notes](RELEASE_NOTES_0.2.0.md). The
[existing HACS submission](https://github.com/hacs/default/pull/16458) is
[back in the review queue](#phase-26v--hacs-review). The 0.1.0 release
and its tag remain unchanged. Follow the [upgrade instructions](../MIGRATION.md#upgrading-from-010).
The [stable Marketplace checks](#phase-26u--stable-marketplace) used
the custom repository with pre-releases disabled. The earlier
[beta tests](#phase-26r--marketplace) are recorded separately.

| Review topic | Change and regression coverage |
| --- | --- |
| Amazon access | Local mode by default on upgrade. ASM uses a dedicated Amazon registration, checks the account on renewal and keeps session cookies in memory. An invalid or expired redirect cannot replace an existing sign-in. |
| Integration boundaries | Light and relay commands use HA states and services. A command waits for a new state report. Legacy Matter bindings retain registry checks. Targeted adoption is removed, including from old saved plans. |
| File ownership | User YAML changes are manual. Explicit execution is blocked even with confirmation. Only two fixed ASM policy paths are writable. A legacy custom folder requires review before saving policies or operating composite lights. Report deletion is confined to the ASM directory. |
| Dependencies | ASM declares `alexapy>=1.40.0,<1.43.0` directly. Alexa Media Player (AMP), Matter and Alexa are optional. |
| Responsiveness | Report lookup, paths, metadata, parsing and writes run in executor jobs. Tests cover service handlers, panel reads, diagnostic reports, links and cleanup. |

### Initial local checks

- On both Windows and Linux, 1,141 integration tests passed. Each system
  passed 69 of 70 repository tests. The permission test ran on Linux and
  the Windows path test ran on Windows. The suites overlap across systems.
- In an isolated Core 2026.12.2 with Python 3.14.4, setup without AMP loaded
  60 services, 19 diagnostic entities and the HTTP panel. The flow rejected
  an invalid redirect. Reconfiguration reloaded the entry exactly once.
  Real alexapy and HA sessions used synthetic HTTP responses for registration,
  refresh, cookie exchange, a session check, inventory and deregistration.
  A missing device list now fails even on HTTP 200.
- HA service calls produced a manual diff, rejected execution without changing
  the source file, and rejected user configuration paths as policy targets.
  A virtual light and relay reported brightness, white temperature and shutdown.
- A separate two-process upgrade from the 0.1.0 tag to the candidate ZIP
  retained the entry ID, all 19 entity IDs, the room map and the report folder.
  The old version used an empty AMP dependency stub. The new one ran without
  it. Existing policy files stayed in place. Custom paths triggered review.
- The minimal test environment lacked optional FFmpeg, TurboJPEG and voice
  processing dependencies. Camera and Assist were outside this test.
- The Italian guides and PDFs cover the candidate. Their nine screenshots
  illustrate the previous panel. Checked all 60 service cards and 59 YAML
  examples with no execution, plus PDF links, metadata and rendered pages.
  The service list retains 253 fields. Of 17 services with an execution
  field, 16 can make changes and one produces a manual comparison only.

### Phase 26G · Standalone upgrade on HA OS

Upgraded an existing 0.1.0 lab installation to the revised candidate on
Core 2026.12.2, Python 3.14.10. A disk snapshot and file backup preceded
the upgrade. Alexa Media Player 5.24.1 pins `alexapy==1.40.0`. Its entry
was disabled and its code moved outside the active component directory.
Core installed `alexapy==1.42.0` for ASM. All 43 packages in the active
dependency tree satisfied their constraints, including requested extras.
Both HA dependencies, frontend and HTTP, loaded. No AMP domain was active.

- Configuration check passed. After restart the running manifest and all
  54 files matched the package. All 60 service schemas matched, including
  253 fields and required flags. The same configuration entry, 19 entity IDs
  and unique IDs, and previous report contents survived the upgrade.
- The panel matched the package. Three anonymous API requests returned 401.
  Setup reported Amazon as unlinked and kept historical reports separate
  from current session and inventory results.
- Reconfigure produced an Italian Amazon link and masked return field.
  A synthetic wrong URL was rejected and the link rotated. The test flow
  was cancelled before registration. A separate regression fix distinguishes
  a provider failure or incomplete registration from a bad pasted URL.
- Windows and Linux each passed 1,143 integration tests and 69 repository
  tests with one platform-specific skip each. No live Amazon credentials
  or physical devices were used.

### Phase 26H · Italian sign-in and live catalog verification

- Reproduced HTTP 404 before the login form on both Italian sign-in
  paths in fresh browser sessions. The equivalent Amazon.com pages
  returned HTTP 200 and a sign-in form. The browser test used newly
  generated links without submitting any account data.
- For the Italian marketplace, the SDK now uses Amazon.com for the
  browser, exact return URL, registration, token refresh and revocation.
  The language is Italian. Cookie exchange and Alexa queries still use
  the Italian marketplace. Other marketplace routes remain unchanged.
- Windows and Linux each passed 1,147 integration tests and 69 repository
  tests with one platform-specific skip. An isolated Core run checked
  the actual SDK and HTTP destinations using simulated responses.
- After the lab upgrade, all 54 files matched the package. The 60 service
  schemas, 19 entity IDs and previous reports passed verification. Opening
  the link from the rendered Italian HA dialog in an empty browser session
  returned HTTP 200 with a visible login field. A malformed return address
  was rejected.
- The tester completed a new registration on Amazon. With AMP inactive,
  ASM reported a linked account. Both the session check and the full
  read-only GraphQL inventory produced new reports. Known device and
  room names matched locally. No account data or inventory is included here.
- Reloading only the ASM entry preserved its identity and all diagnostic
  entity IDs. The panel marked both previous observations as historical.
  A new client obtained fresh credentials from the saved registration
  without an interactive login. The repeated checks succeeded. Two groups
  returned children in a different order. The built-in comparison and an
  independent check of parent and child relationships found no structural
  changes. No Alexa devices, groups or memberships were modified.
- The final Amazon page can show “Page Not Found” even when its URL
  carries a valid code. The revised dialog now explains the exact prefix
  and reminds users to paste the address only in ASM.

### Phase 26I · Shared dependency and separate sign-ins

**2026-12-30 · Core 2026.12.2.** ASM previously required `alexapy==1.42.0`.
Both AMP releases below require an older version. The revised manifest
lets Core select a single compatible installation. ASM uses the Home
Assistant import helper on first Amazon use. Setup, local mode and
diagnostics leave the library unloaded if no other integration needs it.

| HA OS test with both entries enabled | alexapy on disk | alexapy in Core | Result |
| --- | --- | --- | --- |
| AMP 5.24.1 after switching back from 5.27.2 | 1.40.0 | 1.40.0 | Passed on first startup |
| AMP 5.27.2 after upgrading from 5.24.1 | 1.41.0 | 1.41.0 | Passed on first startup |

- With only the manifest changed, both entries reported loaded after the
  upgrade, yet Core was still using 1.40.0 from memory. The deferred import
  fixed that mismatch on a repeat upgrade. Check
  `integration.alexapy_loaded_version` in ASM diagnostics after a session
  check. This value comes from the running process.
- Used unmodified AMP packages and separate Amazon registrations.
  Verified a single installed distribution and all 45 packages in the
  combined dependency tree, the 54 ASM files, 60 services, 253 fields,
  and 19 diagnostic entity IDs. All active media players remained available.
  The initial refresh dropped historical entries for AMP's virtual
  `this_device`. The real Echo players were present.
- Reloaded AMP alone. ASM kept its current session and inventory.
  Reloaded ASM alone. The old reports became historical and a new session
  check and full inventory succeeded without another sign-in. Both entry
  IDs and the post-upgrade entity IDs were stable. The inventory comparison
  found no structural changes. No playback or Alexa writes were requested.
- In isolated Core without AMP, repeated setup, sign-in, session renewal,
  catalog reads, reload and removal with real libraries and simulated HTTP
  for 1.40.0, 1.40.1, 1.40.2, 1.40.3, 1.41.0 and 1.42.0. Versions outside
  this list have not been tested. The live checks covered the two pairs above.
- On both Windows and Linux, 1,153 integration tests passed. Each system
  passed 69 repository tests with one platform-specific skip. The two
  systems cover each other's skip. Updated the Italian guide and PDF.

### Phase 26J · Fresh installation, migration and rollback

**2026-12-30 · HA OS 18.4, Core 2026.12.2, Python 3.14.10.** Stopped
Core, verified a snapshot of the lab VM and kept the original configuration
outside the test installation. Rebuilt the supervised Core container with
an empty configuration and completed onboarding. The existing OS remained
installed. Tests used local ZIPs, synthetic room names and no Amazon account
in the temporary installations.

- **Clean installation.** Verified that ASM, AMP and alexapy were absent.
  Installed only ASM. Core installed alexapy 1.42.0 and all 43 packages
  satisfied their requirements. Local setup produced one entry, 19 diagnostic
  entities and 60 services with 253 fields. The panel matched the package.
  Three anonymous data and action requests returned HTTP 401.
- **Lifecycle.** Duplicate setup was rejected. An invalid return address
  was rejected locally and the sign-in link changed. Cancelled the flow.
  Reconfiguration did not create an account. A reload and a Core restart
  preserved identity and history. Removing the unlinked entry removed its
  entities and services. The panel, summary and data routes returned 404.
  Adding the integration again preserved the report.
- **Upgrade.** Started with the verified 0.1.0 release and its required
  AMP dependency installed but unlinked. Used both the default and a
  customized report directory. Each upgrade preserved the entry and entity
  IDs, room mapping, session report and both policy files. Moving reports
  from the default directory no longer triggers a spurious review. The
  pre-existing custom folder still requires confirmation before a change.
- **Local mode.** A direct YAML audit and inventory refresh without Amazon
  previously returned HTTP 500. Both now return 400 through the HA service
  API and the panel. The panel provides sign-in guidance. Existing reports
  were unchanged and the corrected tests produced no integration log errors.
- **Rollback.** Restored a cold backup of the 0.1.0 configuration after
  the first migration. Verified the original component, services, entry ID,
  entities, options, report and policies before testing the custom folder.
  Finally rolled back both virtual disks and the VM configuration to the
  pre-test snapshot. The original Core container, component hashes, entry
  and entity registries and report digests matched before fresh checks.
  The original 26I build and AMP 5.27.2 loaded with alexapy 1.41.0.
  All media players were available. ASM renewed its session and read the
  catalog with no structural changes. No playback or Alexa writes were
  requested. The rollback restored the pre-test build.
- **Regression coverage.** Windows and Linux each passed 1,155 integration
  tests and 69 repository tests with one complementary platform skip.
  All six isolated alexapy variants from 26I passed again.

### Phase 26K · Removal of a disposable Amazon registration

**2026-12-30 · Core 2026.12.2, alexapy 1.41.0.** Ran the 26J build in
a second Core process on the lab host with a new in-memory configuration,
a loopback listener, no Supervisor socket and no AMP entry. A tester linked
Amazon through the ASM reconfiguration flow. The regular instance retained
both sign-ins throughout the exercise.

- A fresh token request succeeded, the ASM session check passed and a
  reload retained the entry and its registration. Another renewal succeeded.
- Removing that entry through Core made one deregistration request.
  Amazon returned HTTP 200. The local entry, its entities and services
  disappeared. A new local setup did not inherit Amazon access.
- Three fresh requests to renew the removed registration returned HTTP 400
  over about a minute. None produced an access token. The response was
  outside the recognized terminal error codes. This confirms rejection
  during the trial. It does not establish a specific error code, permanent
  revocation or the status of previously issued access tokens.
- Removed the temporary configuration. Reloading the original lab entry
  produced a fresh working session and an unchanged catalog. AMP retained
  its entity IDs and all media players were available. No device controls,
  group edits or playback requests were issued.
- The removal path already warned on failure. The configuration flow
  previously ignored unsuccessful cleanup of a replaced or discarded
  registration. Added a warning without account data. Tested failures
  with synthetic clients, including an account mismatch. A successful
  reconfiguration remains in effect even if cleanup of the old one fails.
- Verified the updated build on the lab host. All 54 files matched
  the package. Opening and cancelling reconfiguration preserved access.
  Session and inventory checks succeeded and no structural changes were
  reported. The live deregistration above preceded the warning change.
  Windows and Linux each passed 1,162 integration tests and 69 repository
  tests with one complementary platform skip. The six isolated alexapy
  variants passed with simulated responses.

### Phase 26L · Switched Matter lights

- Ran the candidate handler and controller outside the installed integration.
  An adapter supplied HA state timestamps, registry metadata and ordinary
  light and switch actions for two designated pairs. No production install,
  configuration edit, Core restart, direct Matter access or Alexa write.
- Reproduced stale saturation after a white-to-blue transition. HA showed
  about 35% instead of 100%. For compatible dual-mode bulbs a single XY
  action now handles saturated transitions when conversion preserves the
  requested color. The controller checks the original brightness and color.
- Initial tests saw a first fresh report as late as 110 seconds. A separate
  run reported the bulb off while power consumption changed. A reconnecting
  Matter bulb now has a shared 120-second startup budget and a short stable
  interval. Late feedback never triggers another write. Normal commands on
  connected bulbs retain the six-second confirmation window.
- Synthetic tests cover delayed and interrupted reports, reversed policy
  reads, supersession, invalid color data and power cycles between reports.
  New controller templates omit the full-brightness fallback. Existing
  installations need manual template review. The live trials used the
  existing templates for display only.
- In the [final physical run](MATRICE_SERVIZI_14A_IT.md#fase-26l--luci-composte)
  all 26 requests had the expected outcomes. Each pair completed two power
  cycles. New HA feedback confirmed brightness, warm and cool whites,
  red, green and blue. Both relays ended off at zero watts. The longer
  delays from exploratory runs were also replayed with simulated reports.
  Power changes support the brightness test. No independent optical
  measurement or voice test was made.
- Windows and Linux each passed 1,178 integration tests and 69 repository
  tests with one complementary platform skip. All six isolated alexapy
  versions passed with simulated cloud responses, including the single XY
  action and generated brightness template in Core. The legacy script
  template retains its original digest. Reviewed both updated Italian PDFs.

### Phase 26M · Review against the five HACS findings

Reviewed the 45 Python modules, the browser code, service declarations
and manifest. The candidate remains local. The published tag is unchanged.

| Finding | Additional checks and fixes |
| --- | --- |
| Credentials | A replaced or unloaded registration cannot refresh the cookie cache or start another request. A late browser flow checks the current entry and attempts to revoke an unused registration. The sidebar delegates requests through [HA's frontend API](https://contributors.home-assistant.io/frontend/reference/hass-object/#fetchwithauth) without reading browser credentials. |
| Integration boundaries | No targeted adoption or access to Matter or Alexa internals. Replacing the runtime also interrupts pending light steps during a policy read or reconnect. Previously dispatched actions cannot be recalled. |
| Configuration ownership | Only the two fixed policies can be written as YAML. Incomplete previews and malformed source reports stop application. Regenerating a valid policy preserves identifiers and notes. Public report destinations under `www` are rejected. [Upgrade instructions](../MIGRATION.md#upgrading-from-010) cover existing files. |
| Dependencies | The manifest declares `alexapy` and the built-in `panel_custom` dependency. An unavailable library gives sign-in guidance. Tested 1.40.0 through 1.40.3, 1.41.0 and 1.42.0 with no AMP installed. |
| Event loop | Diagnostic metadata comes from the loaded integration. Path checks run in workers, including the check before a service executes. A panel load scans the report directory once and retains at most eight files per prefix. |

- Windows and Linux each passed 1,206 integration tests and 69 repository
  tests. Each system skipped one platform-specific test covered by the other.
  Compilation, browser syntax and whitespace checks passed.
- The six isolated Core 2026.12.2 runs covered registration, reconfiguration,
  removal, diagnostic version, anonymous and authenticated HTTP access, manual
  YAML comparison and virtual lights. Amazon responses were simulated.
  See [service evidence](MATRICE_SERVIZI_14A_IT.md#fase-26m--controlli-prima-delle-modifiche)
  and [browser checks](VERIFICA_PANNELLO_IT.md#fase-26m--apertura-dalla-barra-laterale).
- A separate two-process upgrade from 0.1.0 to the candidate ZIP kept the
  entry, 19 entity IDs, 60 services, area map and custom directory. The old
  installation used an empty AMP dependency stub. The new one required
  review of the fixed policy locations. No household installation was changed.

### Phase 26N · Sidebar and guided actions on HA OS

Installed `446c3ac` on a separate HA OS installation running Core
2026.12.2. The device filter treated a reference from Alexa as proof of
an entity in the local HA instance. Reproduced the contradiction between
list and detail, added a regression test and installed the panel fix.
The filter and card now share five states. A filtered list shows the
result count and explains how to clear empty results.

- Verified a backup, the 54 package files and the HA configuration for
  both installations. The entry, 19 ASM entity IDs, 60 services with
  253 fields, user YAML and AMP installation survived each Core restart.
  AMP 5.27.2 and ASM loaded together with alexapy 1.41.0.
- The real sidebar loaded after a page refresh and after returning from
  HA settings. The existing Amazon registration passed the session check.
  A fresh inventory, room audit and rename preview succeeded. Cancelled
  the final dialog and cleared the queue. A second read confirmed unchanged
  names, membership and group structure, allowing for child group order.
  No physical controls or Alexa writes were exercised.
- Anonymous data, summary and action requests returned 401. The standard
  lab user was disabled. Active standard-user coverage came from the six
  isolated Core runs with simulated Amazon responses.
- Windows and Linux each passed 1,207 integration tests and 69 repository
  tests. Each skipped one platform-specific test covered by the other.
  See [browser coverage](VERIFICA_PANNELLO_IT.md#fase-26n--pannello-su-home-assistant-os)
  and [service coverage](MATRICE_SERVIZI_14A_IT.md#fase-26n--operazioni-guidate-su-home-assistant-os).

### Phase 26O · Candidate documentation and release notes

- The [README](../README.md) separates the published 0.1.0 installation
  from the candidate. The [upgrade checklist](../MIGRATION.md#upgrading-from-010)
  covers the existing entry, account linking, fixed policy destinations,
  manual YAML edits, direct service changes and recovery. The
  [pre-release notes](RELEASE_NOTES_0.2.0-beta.1.md) are a draft.
- Refreshed all nine examples and added local mode and the HA entity
  filter. Chrome rendered the panel with synthetic data. The example
  move and verification were simulated. See the [updated panel record](VERIFICA_PANNELLO_IT.md).
- Reviewed the [user manual](pdf/Manuale_Utente_Alexa_Surface_Manager_IT.pdf)
  (21 pages) and [service reference](pdf/Riferimento_Servizi_Alexa_Surface_Manager_IT.pdf)
  (25 pages), including rendered pages, indexes, text, navigation, external
  links and document metadata. Checked 60 service cards and validated 59
  examples against the service schemas without dispatching them. Both
  deletion examples stay commented out. The light controller has no
  copyable example.
- Updated the component README, changelog and two classic help messages.
  The lab results above refer to the 26N build. No new installation,
  Amazon session or device action was needed for the documentation.
- Windows and Linux each passed 1,207 integration tests and 70 repository
  tests. Each skipped one test covered by the other platform. The repository
  checks now compare the guide and release-note versions with the manifest.

### Phase 26P · GitHub validation

The public `main` branch advanced from `391ddd8` to
[`1cc9feb`](https://github.com/zampix1/alexa-surface-manager/commit/1cc9feb30b4f3e029b21521fb4e4e2f799c5ee55).
The first [Tests](https://github.com/zampix1/alexa-surface-manager/actions/runs/53074272948),
[Hassfest](https://github.com/zampix1/alexa-surface-manager/actions/runs/53074272983)
and [HACS](https://github.com/zampix1/alexa-surface-manager/actions/runs/53074272859)
runs passed, including all ten HACS checks. Windows and Linux each passed
1,207 integration tests and 70 repository tests, with one complementary
platform skip. Rebuilding the 26O ZIP reproduced its digest.

The logs also exposed two issues addressed in the follow-up commit.

- Hassfest reported six repeated labels. The translation source now
  references the shared Amazon site label and five configuration errors.
  The English and Italian language files still provide complete text.
  Isolated Home Assistant Core runs loaded all six strings in both languages
  with each of the six tested alexapy versions and simulated cloud responses.
- Integration tests left 27 temporary directories to implicit cleanup.
  The affected tests now release them explicitly, including on failure.
  Repeating the 44 targeted tests with resource warnings enabled produced
  zero such warnings.

The follow-up [Tests](https://github.com/zampix1/alexa-surface-manager/actions/runs/53074891939),
[Hassfest](https://github.com/zampix1/alexa-surface-manager/actions/runs/53074891986)
and [HACS](https://github.com/zampix1/alexa-surface-manager/actions/runs/53074892022)
passed on `903c86b` with zero annotations. No release, tag, live installation
or catalog submission changed in this phase.

### Phase 26Q · Public pre-release

GitHub published [0.2.0-beta.1](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.2.0-beta.1)
as a pre-release on 1 January 2027 at 02:28 UTC. The tag points to
[`bd5129d`](https://github.com/zampix1/alexa-surface-manager/commit/bd5129d3d2d4eee61ca2f12c24aaa198cbfec19c).
The latest regular release remained `0.1.0`. The [release notes](RELEASE_NOTES_0.2.0-beta.1.md)
explain how to retain the configuration entry and link Amazon after upgrading.

- [Tests](https://github.com/zampix1/alexa-surface-manager/actions/runs/53075781221),
  [Hassfest](https://github.com/zampix1/alexa-surface-manager/actions/runs/53075781207)
  and [HACS](https://github.com/zampix1/alexa-surface-manager/actions/runs/53075781264)
  passed without warnings or annotations on the tagged commit. Windows and
  Linux each passed 1,207 integration tests and 70 repository tests, with
  one platform-specific skip covered on the other system.
- Anonymous downloads of the release page, installation ZIP, both Italian
  PDFs and [SHA256SUMS.txt](https://github.com/zampix1/alexa-surface-manager/releases/download/0.2.0-beta.1/SHA256SUMS.txt)
  returned HTTP 200. All four assets matched the local files and GitHub's
  digests. All three checksums in the public file matched. The ZIP is
  425,133 bytes with SHA-256
  `78bf50f234a6bde3aa664612b6dc6d1777b65dac7054c5b19b5ecb217149ead4`.
- All 233 files in the [public tag archive](https://github.com/zampix1/alexa-surface-manager/archive/refs/tags/0.2.0-beta.1.zip)
  matched the tested commit. All 54 component files matched the installation
  ZIP. Only the component README and changelog changed inside the ZIP since
  `903c86b`. The two attached PDFs matched the copies in the tag.

### Phase 26R · Marketplace

**2027-01-01 · HA OS 18.4, Core 2026.12.2.** A verified disk snapshot
preceded the tests. The built-in Marketplace used the custom repository.
The [test matrix](MATRICE_SERVIZI_14A_IT.md#fase-26r) records the version
choices and recovery steps. The test used the Marketplace manager and
administrator WebSocket calls. Browser controls were outside its scope.

- **Fresh install.** A temporary Core started with empty storage, normal
  dependency installation and no AMP or `alexapy`. Selecting
  `0.2.0-beta.1` installed the published component. Local setup loaded
  `alexapy` 1.42.0 and survived another start and an entry reload.
  In two separate trials, enabling pre-releases and omitting the install
  version fetched `0.1.0` despite the beta offer. Explicitly selecting
  the beta before the first restart recovered the installation.
- **Upgrade.** A second isolated Core installed and loaded the published
  `0.1.0` with AMP code present and no Amazon account. Enabling
  pre-releases raised the update. Calling `update.install` on ASM without
  a version installed the beta. Marketplace reported `pending-restart`
  while the running manifest still showed `0.1.0`. After restart the
  beta opened in local mode. The configuration entry, 19 entity IDs
  and unique IDs, room mapping, sample policies, report and user YAML
  survived. [Link Amazon through ASM](../MIGRATION.md#start-020)
  to use cloud features.
- **Connected lab.** The Marketplace record tracked `0.1.0` while a
  development build already ran locally. This separate check used
  Marketplace's existing GitHub connection. Toggling pre-releases
  changed the offer from stable to beta. The release notes and checksum
  matched. Installation, configuration check and restart succeeded.
  The loaded panel and all 54 files matched the public ZIP. The existing
  ASM sign-in, AMP 5.27.2, `alexapy` 1.41.0, entity identities and report
  history survived. Session, inventory and comparison succeeded with no
  structural changes. No device or Alexa configuration was changed.

The temporary instances used cached public GitHub API responses after
the anonymous request limit was reached. Marketplace downloaded the
component archives directly from GitHub. All 54 files matched the
corresponding public ZIP at each version. The connected lab used live
metadata throughout. No credentials were shared with the temporary
instances.

Windows and Linux each passed 1,207 integration tests and 70 repository
tests. Each platform ran the test skipped on the other. Compilation,
panel JavaScript checks and two byte-identical ZIP builds passed. The
repository guides and PDFs now describe the version choice. The tag and
published release assets remain unchanged.

### Phase 26S · 0.2.0

The manifest, Python metadata, both changelogs and guides target the
same regular version. This is a local freeze. No tag or published asset
was changed. The five review items above were checked again.

- **Sign-in.** The configuration flow owns its Amazon
  registration. The client does not read AMP entries or cookie files.
- **HA integration boundaries.** Light commands use public services and
  state reports. There is no Matter cache mutation or secondary Alexa
  configuration for adoption. Old adoption plans cannot run.
- **Configuration writes.** The user reviews YAML changes. Only the two
  policy files in ASM's own folder accept policy updates. Tests exercise
  explicit execution attempts, alternate paths and links.
- **Dependency declaration.** The manifest requires
  `alexapy>=1.40.0,<1.43.0` independently of AMP.
- **Event loop.** Report selection and file operations use executor jobs.
  The first physical plan no longer imports the repair modules inside an
  async handler. Early setup failure skips an unnecessary import of the
  diagnostics coordinator. Both regressions failed before the fixes.

The [panel checks](VERIFICA_PANNELLO_IT.md) used synthetic data. Three
viewport sizes covered 18 screens each and 10 recovery cases each.
All 29 stress cases and three uncertain responses passed. Separate
browser checks covered HA theme changes and system fallback at four
widths. The 11 manual screenshots were regenerated. The two PDFs cover
21 and 25 pages, including all 60 service entries.

An initial run caught a regression in the activity label for earlier
sessions. The final panel keeps **Lettura precedente** for successful
historical reads and gives failures and incomplete inventories priority.
On Windows and Linux, all 1,214 integration tests passed. Each system
also passed 70 of 71 repository tests. The skipped Windows path and
Linux permission checks each passed on the other platform. Compilation,
panel syntax and the manifest and service checks passed.

An isolated Home Assistant Core 2026.12.2 on Python 3.14.4 ran without AMP
with alexapy 1.40.0, 1.40.1, 1.40.2, 1.40.3, 1.41.0 and 1.42.0 in turn.
All six runs loaded 60 services and 19 diagnostic entities and exercised
setup, access checks, the sidebar, reconfiguration, virtual lights, reload
and removal. Amazon responses were simulated. No blocking-call warnings
were observed in the six runs.

### Phase 26T · Public release

GitHub published [0.2.0](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.2.0)
on 1 January 2027 at 22:29 UTC as a regular release. The public latest
release endpoint returned the same release ID. The tag resolves to
[`b4aeabc`](https://github.com/zampix1/alexa-surface-manager/commit/b4aeabc51bdaa0a704cf999c5acd6850675e1bf5).
Compared with the 26S ZIP, only the component README and changelog
changed. This accounts for the new checksum. The executable files and
manifest match the frozen build.

| Workflow on the tagged commit | Result |
| --- | --- |
| [Tests](https://github.com/zampix1/alexa-surface-manager/actions/runs/53209381434) | 1,214 integration tests passed. 70 repository tests passed on Linux. The Windows path check passed locally on Windows, where the Linux permissions check was skipped. All 54 installation files matched the repository archive. |
| [Hassfest](https://github.com/zampix1/alexa-surface-manager/actions/runs/53209381257) | One integration checked, zero invalid. |
| [HACS](https://github.com/zampix1/alexa-surface-manager/actions/runs/53209381366) | All ten automated validations passed. Catalog inclusion still requires review. |

Two local builds produced the same 427,725-byte
[installation ZIP](https://github.com/zampix1/alexa-surface-manager/releases/download/0.2.0/alexa_surface_manager-0.2.0.zip).
Its SHA-256 is `be6a249f47d80c325c6b04de6e3df44e034603eb47c06d91c3c524b3025674e1`.

Anonymous HTTPS requests returned 200 for the release page, metadata,
all four attachments and the source ZIP. The installation ZIP, both
Italian PDFs and [SHA256SUMS.txt](https://github.com/zampix1/alexa-surface-manager/releases/download/0.2.0/SHA256SUMS.txt)
matched the local files and GitHub asset digests. All three checksums
in the downloaded list matched. All 235 files in the public source
archive matched the tagged commit. The published notes matched the
prepared notes with tag-specific links.

### Phase 26U · Stable Marketplace

**2 January 2027 · Core 2026.12.2.** A verified disk snapshot preceded
the [three installation paths](MATRICE_SERVIZI_14A_IT.md#fase-26u--marketplace-e-versione-stabile).
The built-in Marketplace used the custom repository, live GitHub metadata
and public archives. Pre-releases were off during every installation.
No call specified the destination version. Tests exercised the Marketplace
manager and administrator WebSocket API. Browser controls and discovery
in the default catalog were outside the test.

| Starting point | Result |
| --- | --- |
| Empty temporary Core | No AMP, alexapy or prior storage. Marketplace chose 0.2.0. Normal dependency installation selected alexapy 1.42.0. Local setup, another startup and an entry reload passed. |
| Published 0.1.0 | A separate temporary Core installed the old tag explicitly with AMP code and no Amazon account. The update entity offered 0.2.0 automatically. After `update.install` and restart, ASM opened in local mode with its existing entry, diagnostic IDs, room mapping, sample policies, report and user YAML intact. Entry reload also passed. |
| Published 0.2.0-beta.1 | The connected installation retained the 0.2.0 offer after disabling pre-releases. Notes and checksum matched. The update, configuration check and restart succeeded. AMP 5.27.2 and alexapy 1.41.0 remained loaded. The ASM registration, entry and entity identities, configuration and saved reports matched the pre-update checks. |

Both upgrades reached `pending-restart` with 0.2.0 on disk while the
running manifest still identified the prior version. After restart all
three paths loaded 0.2.0 and its panel, with 54 of 54 files matching the
public ZIP, 19 diagnostic entities and 60 services. On the connected
installation all 253 fields and required flags matched. The sidebar
module matched the release. The existing sign-in passed a fresh session
check, a complete inventory read and a comparison with no structural
changes. No Alexa configuration or device was changed.

The connected system finished with pre-releases off, no pending upgrade,
no related repairs and no temporary test containers. The reviewed log
contained no related errors or blocking-call warnings. Two custom
integration notices and two rejected anonymous API checks were expected.

**Local regression checks.** Windows and Linux each passed 1,214 integration
tests. One Windows timing warning did not recur on a repeat of all seven
tests in that module. A rebuild exposed a packaging difference of one
creator-system byte per ZIP entry. The builder now sets that field to
the published value on both platforms. A new test failed on Linux before
the fix. Afterwards, both platforms reproduced the exact published ZIP
and passed 71 of 72 repository tests. Each platform-specific skip passed
on the other system. The tag and published attachments remain unchanged.

### Phase 26V · HACS review

**2 January 2027.** Pushed [`2004ed9`](https://github.com/zampix1/alexa-surface-manager/commit/2004ed943b1c86a6867b09d3475dc528e9ccc5ef).
All 54 integration files matched the 0.2.0 release.
[Tests](https://github.com/zampix1/alexa-surface-manager/actions/runs/53224913737)
passed all 1,214 integration tests and 71 repository tests on Linux.
The Windows path test was skipped on Linux and passed on Windows in
[26U](#phase-26u--stable-marketplace).
[Hassfest](https://github.com/zampix1/alexa-surface-manager/actions/runs/53224913748)
reported zero invalid integrations and
[HACS](https://github.com/zampix1/alexa-surface-manager/actions/runs/53224913775)
passed all ten checks.

Updated [hacs/default#16458](https://github.com/hacs/default/pull/16458)
with the stable release, checks on the tagged commit and results for all
three Marketplace installation paths. The
[reply](https://github.com/hacs/default/pull/16458#issuecomment-8295077074)
links each of the [five findings](https://github.com/hacs/default/pull/16458#pullrequestreview-6538465951)
to the relevant code or tests and asks for another review. GitHub recorded
the switch from draft to ready for review at 00:50 UTC. The earlier
request for changes was still the latest reviewer decision.

**Next step.** After catalog inclusion, verify search and installation
on a clean instance without adding the custom repository. Until then,
use the [Marketplace instructions](INSTALLATION_CONTRACT.md#marketplace).

## Phase 25E · HACS submission

**2026-12-28.** Updated the [existing submission](https://github.com/hacs/default/pull/16458)
with the regular release, the two Marketplace results and passing
[HACS](https://github.com/zampix1/alexa-surface-manager/actions/runs/52355255451)
and [Hassfest](https://github.com/zampix1/alexa-surface-manager/actions/runs/52355255414)
runs on the tagged commit. Verified the edited description and the
[reply to the reviewer](https://github.com/hacs/default/pull/16458#issuecomment-8161033288).
At the time of the reply the PR was open. The installation tests used
the custom repository. Inclusion in the default catalog requires a
separate decision by HACS.

## Phase 25D · Marketplace with prereleases disabled

**2026-12-28 · Core 2026.12.2.** Both [installation paths](MATRICE_SERVIZI_14A_IT.md#fase-25d)
selected `0.1.0` without a version override. All 54 files matched
the public ZIP and both Core processes loaded the release after restart.

- **Clean install.** In an isolated Core without accounts, the built-in
  Marketplace manager registered the custom repository and read the public
  releases from GitHub. Only 0.1.0 was offered. The test exercised the
  manager directly, excluding the graphical GitHub connection flow. Using
  the manager already started by Core fixed a storage conflict in the test
  harness. Verified persistence, permissions, unload, reload and removal.
- **Upgrade.** On an existing beta.3 installation with GitHub connected,
  disabling prereleases refreshed the repository and surfaced the update.
  Home Assistant showed the release link, notes and ZIP checksum.
  `update.install` selected the offered version. Before restart the loaded
  manifest still said beta.3. After restart it said 0.1.0. Confirmed one
  repository record, the existing configuration and update entity, 19
  diagnostic IDs, saved reports, 60 services and 253 fields. Prereleases
  stayed disabled. No further ASM update was pending.

## Phase 25C · Public release

**2026-12-28 · [Alexa Surface Manager 0.1.0](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.1.0).**
GitHub published the first regular release at 18:13 UTC. The public
latest-release API returned `0.1.0` with both `draft` and `prerelease`
set to `false`. The tag points to
[`4f715db`](https://github.com/zampix1/alexa-surface-manager/commit/4f715dbe06bcd594cd2383b5193a0d466751644e).

- [Tests](https://github.com/zampix1/alexa-surface-manager/actions/runs/52355255444),
  [Hassfest](https://github.com/zampix1/alexa-surface-manager/actions/runs/52355255414)
  and [HACS](https://github.com/zampix1/alexa-surface-manager/actions/runs/52355255451)
  passed on the tagged commit before publication. All 1,111 integration
  tests passed. Windows and Linux together covered all 70 repository tests.
- Anonymous downloads of all four assets returned HTTP 200. The ZIP, both
  Italian PDFs and [SHA256SUMS.txt](https://github.com/zampix1/alexa-surface-manager/releases/download/0.1.0/SHA256SUMS.txt)
  matched the local files byte for byte and agreed with GitHub's asset
  digests. The three entries in the downloaded checksum file also matched.
- The [public tag archive](https://github.com/zampix1/alexa-surface-manager/archive/refs/tags/0.1.0.zip)
  contained 228 files. All 54 installation paths and contents matched the
  [manual ZIP](https://github.com/zampix1/alexa-surface-manager/releases/download/0.1.0/alexa_surface_manager-0.1.0.zip).
  Both attached PDFs matched their copies in the tag.

The [Marketplace trials](#phase-25d--marketplace-with-prereleases-disabled)
and [HACS follow-up](#phase-25e--hacs-submission) followed publication.

## Phase 25B · Package verification

**2026-12-28.** A clean build reproduced the 0.1.0 candidate from
[`cb1d6e7`](https://github.com/zampix1/alexa-surface-manager/commit/cb1d6e71d15ecf1b9d6b09bc13e73544a578e348).
All 54 paths and file contents matched the integration directory used
by Marketplace. The ZIP is 415,567 bytes. Its SHA-256 is
`94158f6cf2230a30c5ddcddc9ebc4ff2ac91aa737347088743ede8d6b310b4df`.
The checksum file covers the installation ZIP and both Italian PDFs.
The source archives generated by GitHub contain the entire repository.

## Phase 25A · Preparing 0.1.0

**2026-12-28 · Regular release candidate.** The
[HACS review](https://github.com/hacs/default/pull/16458#pullrequestreview-6531309095)
requested a regular release so that users can install ASM with
prereleases disabled. The [reply](https://github.com/hacs/default/pull/16458#issuecomment-8159365655)
confirms preparation. Catalog inclusion is still pending.

- Compared all 54 package files with the published `0.1.0-beta.3` tag
  at `0a70661`. Only the manifest version and bundled changelog differ.
  The panel, service definitions, permissions and light controllers
  are unchanged. Version tests distinguish `0.1.0` from its betas.
- Updated the [installation instructions](INSTALLATION_CONTRACT.md#marketplace),
  [Italian guide](MANUALE_UTENTE_IT.md) and [service reference](RIFERIMENTO_SERVIZI_IT.md).
  Reviewed both PDFs (19 and 25 pages), their links and all 59 YAML
  examples against the service schemas without executing any actions.
- All 1,111 integration tests and 22 Chromium suites passed locally.
  The 70 repository tests had one platform skip on Windows for file
  permissions. The [Linux job](https://github.com/zampix1/alexa-surface-manager/actions/runs/52354284513)
  passed that case. Its Windows path test passed locally. Browser scenarios used synthetic data
  and a saved first-use response. The lab upgrade recorded below
  covers the two published betas.

## Phase 24F · Published Marketplace upgrade

**2026-12-26 · Core 2026.12.2.** The lab now runs the published
[`0.1.0-beta.3`](#phase-24e--public-prerelease). Marketplace, ASM and
Alexa Media Player loaded after restart. Installed and available
versions agree, with one repository record and no pending update.

- [Reproduce the upgrade](MATRICE_SERVIZI_14A_IT.md#fase-24f). The
  pre-test lab held a local candidate while Marketplace recorded beta.2.
  We backed it up, reinstalled the public beta.2 through Marketplace
  and verified its 53 files and running panel. With GitHub connected
  and prereleases included, the offer appeared during reinstallation
  and persisted across restart before opening the repository page.
  No manual refresh preceded the update. Idle discovery latency is unknown.
- Home Assistant showed the public notes, checksum and release link.
  We targeted only ASM with `update.install` and supplied no version.
  All 54 files matched the public ZIP. The offer cleared before the old
  panel and service descriptions were replaced in memory. Restart Core
  to finish the upgrade. The entry, options, 19 diagnostic IDs and saved
  report contents survived. The loaded schemas have 60 services and
  253 fields, including `ha_state` on `build_master_feature_create_plan`.
- The custom repository appeared under integrations. Its
  `integration_categories` list remained empty after a post-install
  refresh. This Core reads that list from default catalog data. The
  installed manifest declares `other_ecosystems`. See the
  [search instructions](INSTALLATION_CONTRACT.md#marketplace).
- Separate Core processes verified fresh install and upgrade with public
  tags, custom options, recovery from a deliberately damaged local package,
  concurrent submissions and virtual light controllers. No household
  device commands were issued. All [22 Chromium suites](VERIFICA_PANNELLO_IT.md#fase-24f)
  and 1,111 integration tests passed. Of 70 repository tests, 69 passed
  on Windows and the permissions test passed as an unprivileged user on
  Linux. No changes to the integration, release assets or tags were needed.

## Phase 24E · Public prerelease

**2026-12-26 · [0.1.0-beta.3](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.1.0-beta.3).**
Published as a GitHub prerelease. The tag points to
[`0a70661`](https://github.com/zampix1/alexa-surface-manager/commit/0a70661e24edb819f832b0378c3ac347005c199d).
[Tests](https://github.com/zampix1/alexa-surface-manager/actions/runs/51883369972),
[Hassfest](https://github.com/zampix1/alexa-surface-manager/actions/runs/51883370099)
and [HACS](https://github.com/zampix1/alexa-surface-manager/actions/runs/51883369926)
passed on that revision.

- Downloaded the release page, metadata, notes and all four assets without
  authentication. Compared the downloaded bytes with the reviewed files
  and verified the three entries in [SHA256SUMS.txt](https://github.com/zampix1/alexa-surface-manager/releases/download/0.1.0-beta.3/SHA256SUMS.txt).
- The [installation ZIP](https://github.com/zampix1/alexa-surface-manager/releases/download/0.1.0-beta.3/alexa_surface_manager-0.1.0-beta.3.zip)
  is 415,481 bytes. Its SHA-256 is
  `d8ff5ee50e123f8a934b66022823d2ed24dcad5424b743f98875ab6eb12ad475`.
  The component paths and hashes match all 54 files in both the
  downloaded GitHub tag archive and the local Git tag.
- The tag retains the documentation available during testing. The attached
  Italian user manual (19 pages) and service reference (25 pages) have the
  updated beta.3 installation instructions and version labels. The
  corresponding Markdown sources and PDF checks are on `main`.

The [24F trial](#phase-24f--published-marketplace-upgrade) verified the
Marketplace offer and upgrade from the published beta.2.

## Phase 24D · GitHub validation

**2026-12-26 · Candidate `0.1.0-beta.3`.** Synced the 20 pending commits
to the public `main` branch through `184dc17`. All three hosted checks
passed. [HACS reported a missing category](https://github.com/zampix1/alexa-surface-manager/actions/runs/51882630155).
The [corrected revision](https://github.com/zampix1/alexa-surface-manager/commit/7e337428244f1973b1eef7793c00f19fc8d2c76c)
declares [Other ecosystems](https://contributors.home-assistant.io/core/integrations/categories/#other-ecosystems).
The package test checks this field in the ZIP.

| Hosted check on `7e33742` | Result |
|---|---|
| [Tests](https://github.com/zampix1/alexa-surface-manager/actions/runs/51883171454) | Passed on Linux. All 1,111 integration tests and 69 of 70 repository tests passed. The Windows path test was skipped here and passed locally on Windows. The Unix permission test passed on Linux. |
| [Hassfest](https://github.com/zampix1/alexa-surface-manager/actions/runs/51883171482) | Passed. |
| [HACS](https://github.com/zampix1/alexa-surface-manager/actions/runs/51883171443) | Passed, including category validation. The warning was resolved. |

The previous whitespace check examined only uncommitted edits. A local
fixture reproduced a false pass on a clean checkout with committed trailing
spaces. The new check rejected it and passed after correction. The hosted
job checked `184dc17..7e33742`. The initial `5c0cc77..184dc17` range was
also checked locally.

The manual archive matches all 54 integration files in the tested commit.
Its SHA-256 is `d8ff5ee50e123f8a934b66022823d2ed24dcad5424b743f98875ab6eb12ad475`.
Compared with the lab build installed in 24C, only the category in
`manifest.json` changed. The 24D archive has not been installed in the lab.

The [24E publication](#phase-24e--public-prerelease) used this package.
The [24F trial](#phase-24f--published-marketplace-upgrade) covered the update offer.
The [24C usability exercise](#phase-24c--first-access-and-error-recovery)
was scripted. Independent first-use feedback remains useful.

## Phase 24C · First access and error recovery

**2026-12-26 · Core 2026.12.2.** The 24C lab build superseded the
24B package. Its 54 runtime files and the served panel matched the local
beta.3 candidate, archive SHA-256
`fb7748a00d248bba36c12977c59684e8c9bbf45be37de8d5ae194e85b4224446`.
At that point the main lab Marketplace record still tracked the published beta.2.

- [Recovery walkthrough](VERIFICA_PANNELLO_IT.md#fase-24c). A failed
  first request now leaves one read-only retry. An inventory failure
  makes the next explicit attempt check the session again. Warnings about
  an interrupted send survive repeated reloads in the same tab with
  session storage. Only a fresh complete inventory clears the warning.
- [Command guide](MATRICE_COMANDI_IT.md#fase-24c). An uncertain device
  change can be checked without repeating the write. A matching readback
  describes the observed state and retains the original uncertain receipt.
  A move still requires evidence of the destination before source removal.
- [Installation and failure tests](MATRICE_SERVIZI_14A_IT.md#fase-24c).
  Repeated clean installation, rollback and upgrade from the published
  beta.2 with a local catalog for the candidate. Verified the original
  reports, 19 diagnostic IDs, options, 60 services and 253 fields.
  Isolated Core tests use simulated Amazon responses and virtual lights.
- The browser checks used the served HTML with a clean Core response
  and synthetic faults. All 22 Chromium suites passed. The controller
  retry test now advances a simulated clock to avoid depending on OS
  scheduling under load. Production timing is unchanged. All 1,111
  integration tests passed. Of 70 repository tests, 69 passed on Windows
  and the permission case passed as an unprivileged user on Linux.

**Scope.** This was a scripted usability walkthrough. Hosted validation
followed in [24D](#phase-24d--github-validation). No tag or release
was created in 24C.

## Phase 24B · Marketplace installation and upgrade

**2026-12-26 · Core 2026.12.2.** The 24B candidate was installed in
the lab. The [installation record](MATRICE_SERVIZI_14A_IT.md#fase-24b)
and [panel checks](VERIFICA_PANNELLO_IT.md#fase-24b) distinguish three cases.

- A fresh installation and an upgrade from the original beta.2 both
  passed after a new Core process loaded the saved configuration.
  Marketplace downloaded beta.2 from GitHub. A temporary local catalog
  and loopback server supplied the unpublished beta.3 source archive.
  The failure test restored all 53 beta.2 files after encountering a
  missing manifest version.
- The new options form could strip whitespace from existing literal
  names, changing a mapping or rejecting two distinct names as duplicates.
  Preserving prefilled names fixed this regression. The upgrade test
  saved the native form with a custom output directory and two such keys.
- The primary lab Core loaded the 54 files produced by the isolated
  Marketplace upgrade. Its Marketplace record still tracked the published
  beta.2. The served panel and files match the corrected manual package,
  SHA-256 `b184b7376fd9133b5bcdf296cbbda1b5096cbee92fdc65ef5516ef208a9a07dd`.
  This package supersedes the phase 24A build. Preserve the existing
  entry and recheck the package at the release commit.

The public tests now check the shipped guides and synthetic policy files
instead of skipping seven cases tied to the original private checkout.
All 1,107 integration tests passed. Of 70 repository tests, 69 passed on
Windows and the permission-denied case passed separately on Linux as an
unprivileged user. All 20 Chromium suites passed, including 29 stress cases.
The installed-code checks used virtual lights, a simulated Matter client
and simulated Alexa responses. No physical or cloud actions were tested.

**Follow-up.** Phases 24D–24F covered hosted checks, publication and
the public upgrade. Observing a first-time user completing a recovery
task without coaching remains useful.

## Phase 24A · 0.1.0-beta.3 candidate

**2026-12-26 · Local release review.** The manifest, project metadata,
changelogs, manuals and release tests target `0.1.0-beta.3`. References
to beta.2 in earlier entries describe the builds tested at that time.
The published download links still point to beta.2. No tag or release
was created during 24A. The corrected build was installed in phase 24B.

- [Service checks](MATRICE_SERVIZI_14A_IT.md#fase-24a) cover binding
  validation, reliable relay feedback and attribution of external devices.
  Existing YAML remains untouched. Recheck the relay and validate the
  whole policy file if an existing light stops accepting commands.
- [Browser regressions](VERIFICA_PANNELLO_IT.md#fase-24a) cover the guided
  and classic views, interrupted changes and read-only light status.
  The manual and reference use synthetic examples. Both PDFs were rendered
  and checked for link targets, embedded content and metadata.
- Local results: 1,099 integration tests and 69 repository tests passed.
  Seven cases require private fixtures excluded from this repository and
  one Unix permission check was skipped on Windows. The 20 browser suites
  passed serially, including all 29 stress cases. The desktop and narrow
  layouts were checked with synthetic data. See the matrix for scope.
- The [24B check](#phase-24b--marketplace-installation-and-upgrade)
  started from this revision and repeated the package comparison after
  correcting the options flow.
- Remote Tests, Hassfest and HACS checks and any public release are
  separate steps. Recheck the offered upgrade after tagging and keep the
  uncoached recovery exercise separate from technical tests.

## Phase 23H · Switched light status

**2026-12-26 · Installed in the lab.** All 54 files and the served panel
matched the candidate after restart. The 60 services, 253 fields, 19
diagnostic IDs and existing reports were preserved. The isolated virtual
light checks passed again using the installed files.

The [status guide](USO_QUOTIDIANO_IT.md#come-leggere-lo-stato-di-una-luce-composta)
explains the read-only view. A reliable relay-off state takes priority over
the bulb. While powered, a report must be newer than the relay transition.
Restored and estimated samples cannot overwrite a previously observed
on/off value. The panel retains one sample per binding in memory between
reads and clears it on reconfiguration. There is no background polling.

The [test matrix](MATRICE_SERVIZI_14A_IT.md#fase-23h) distinguishes lab
coverage from a physical power cycle observed with the local reader.
Existing light templates, control services and Alexa exposure are unchanged.
The development manifest still identifies beta.2. No release was created.

## Phase 23G · White temperature limits

**2026-12-26 · Lab installation and physical template check.** New
HA state and verified Matter actions read both bulb limits on each
request. Positive integer Kelvin requests outside a valid range use the
nearest endpoint. Missing or invalid limits leave the original request
for service validation. Script actions and direct service checks are
unchanged. See the [upgrade instructions](USO_QUOTIDIANO_IT.md#quando-il-bianco-richiesto-supera-i-limiti-della-lampadina).

The [test matrix](MATRICE_SERVIZI_14A_IT.md#fase-23g) separates virtual
Core checks from physical HA feedback. The lab runs the new generator.
For the physical test only the generated temperature expression was
updated, with the previous controller still installed. A local preset
override is no longer needed. This completes the deferred switched-bulb
exercise from 23F. There is no automatic rewrite of existing YAML.
The development manifest still identifies beta.2.

## Phase 23F · Read-only migration preparation

**2026-12-22 · No deployment.** The [migration checklist](USO_QUOTIDIANO_IT.md#migrare-una-luce-già-presente-senza-accenderla)
covers an existing tunable-white template with a switched supply. The
creation plan proposes an identity for a new light. Preserve the existing
registry identity when adapting the template and keep the original script
actions available for rollback. Keep site files and backups private.

The [local rehearsal](MATRICE_SERVIZI_14A_IT.md#fase-23f) checked the
generated CCT actions and mixed policy with simulated services. The lab
runtime remains at 23E. Before switching a live template, verify that the
running build supports the HA state option and resolves the intended policy
directory. The published beta.2 predates this controller.

Physical feedback and power recovery remain unverified for this migration.
Schedule them separately. A same-value report may leave no state transition
in history, and restoring power can illuminate a bulb before it reconnects.

## Phase 23E · Virtual lights on Home Assistant

**2026-12-22 · Installed development build, Core 2026.12.2.** All 54 files
matched the candidate after restart. ASM, Alexa Media Player and Marketplace
loaded. The panel matched the package. All three anonymous API checks returned
401. The manifest still says beta.2. This was a direct lab installation.

The [controller checks](MATRICE_SERVIZI_14A_IT.md#fase-23e) ran in isolated
Core instances with the installed code, real template lights and virtual
switch and bulb platforms. New `ha_state` templates keep Kelvin values
throughout. The script and verified Matter paths retain their existing
formats. Existing configurations require a manual template update.

Local checks passed 1,075 integration tests and 69 repository tests with
eight skips. All 19 browser suites passed using synthetic data. The isolated
Core stress suite also passed concurrent reads, duplicate submissions,
session expiry and recovery after a lost response.

Next, compare HA reports with physical output across a power cycle on an
approved non-Matter bulb. An optimistic HA report passed the virtual test
without independent device confirmation. No household devices were operated.

## Phase 23D · Explicit Home Assistant state feedback

**2026-12-18 · Local development only.** The [light workflow](USO_QUOTIDIANO_IT.md#verifica-tramite-home-assistant)
adds the optional `ha_state` flag to the creation plan. The 60 services
now expose 253 form fields. Keep the existing Matter checks and script
defaults. Only the reviewed `ha_state_platform` in the policy enables
the new runtime path. Never silently switch a failed Matter binding.

The [offline checks](MATRICE_SERVIZI_14A_IT.md#fase-23d) use synthetic
HA states and a simulated registry. Before distributing this change,
check the generated template on isolated Core and exercise an approved
non-Matter test bulb through a power cycle. Verify delayed, missing and
optimistic reports separately. No installation or physical test in 23D.
The lab baseline at that point was 22C. The manifest still identifies beta.2.

Local checks passed 1,074 integration tests and 69 repository tests with
eight skips. Both PDFs were rendered and reviewed (42 pages, 59 validated
examples). The panel syntax and offline dialog checks passed. The HA
state tests cover supersession, delayed and stale feedback, capability
changes and replacement of a registered bulb during reconnection.

## Phases 23A–23C · Echo sensor investigation paused

**2026-12-17 · Documentation only.** The [Italian findings](SENSORI_ECHO_IT.md)
separate capability discovery, sample timestamps and physical observations.
Motion detection was disabled on all four tested Echo Dot devices. On the
one tested for control, HTTP 200 included a per-device `NOT_FOUND` error.
Light and temperature samples were over two hours old at the last check,
even though reachability had a much newer timestamp. A disabled detector
cannot establish that a room is empty.

The routine catalog advertised occupancy and temperature triggers. Phase
23C stopped after read-only checks. No routine was created, so the effect
of a routine on sensor updates remains untested. Keep this investigation
outside beta.3. The installed baseline during that investigation was 22C.

**Release follow-up.** See the phase 24A entry above and the
[archive comparison procedure](../CONTRIBUTING.md#versioning).

## Phase 22C · Interrupted requests and concurrent tabs

**2026-12-16 · Core 2026.12.2.** The lab now runs the development build
from this phase. Its manifest still says `0.1.0-beta.2`. Check the package
against the commit. The published tag has different contents.

- [Core checks](MATRICE_SERVIZI_14A_IT.md#fase-22c) exercised real HTTP and
  service handlers in a temporary instance with a simulated Alexa account.
  Keep the isolated environment and socket checks described in 22B.
  The persistent lab passed all 54 file comparisons after restart, with
  the expected panel, 60 service schemas, 252 fields and 19 diagnostic IDs.
- [Panel checks](VERIFICA_PANNELLO_IT.md#fase-22c) include two tabs sharing
  one account, interrupted moves and out-of-order replies. The write guard
  covers a single service invocation. After an interrupted move, check
  both rooms before proposing a correction. Never retry a lost reply blindly.
- Python suites passed 1,129 tests with eight skips. All 19 browser suites
  passed, including 29 stress scenarios. No live Alexa commands were sent.
  Hosted workflows and a published upgrade remain outside this check.

**Next checks.** Observe a new user recovering from a lost reply without
coaching. Assign a distinct candidate version before release and verify
the [package](../CONTRIBUTING.md#versioning) and the offered Marketplace
upgrade from the published beta.2.

## Phase 22B · Marketplace installation and upgrade

**2026-12-16 · Core 2026.12.2.** The lab ran the integration from
`c07f649`. The distribution checks and documentation added in 22B leave
these 54 files unchanged. Keep the published beta.2 tag intact.

- [Installation evidence](MATRICE_SERVIZI_14A_IT.md#fase-22b) separates
  GitHub downloads from a local commit served over loopback to an isolated
  Marketplace instance. The real update entity rejected the same version
  and accepted the commit. The resulting component was staged on the
  persistent lab instance. The panel and file hashes matched after restart.
- At that stage the lab still tracked beta.2 in Marketplace. Its version string alone
  cannot identify the tested code. Check the commit, files, served panel,
  existing entry, options, 19 diagnostic IDs and saved reports. No Alexa
  commands were part of the test.
- Start temporary Core instances with a clean environment. A separate
  config directory and TCP port still allow the HTTP server to inherit
  the Supervisor socket path and unlink it on shutdown. Two automatic
  restarts occurred during the first run. Verify that the test server
  has no Supervisor socket, then compare the primary Core start time
  and socket identity before and after each case. Leave the watchdog on.
  All four cases passed again with the same socket and start time,
  zero watchdog warnings and zero ASM or Marketplace errors.
- [Browser evidence](VERIFICA_PANNELLO_IT.md#fase-22b) covers saved
  preferences, obsolete queue data and repeated clicks. Both Python
  suites passed 1,120 tests with eight skips. All 18 browser suites passed.
  Hosted HACS and Hassfest jobs were outside this local run.

**Next checks.** Observe a first-time user without coaching. Before
distribution, give the next candidate its own version and run the
[package comparison](../CONTRIBUTING.md#versioning) at that commit.
After publication, verify the offered update from beta.2 on an instance
running the published tag. No new release was published in 22B.

## Phase 22A · Illustrated guides and panel consistency

**2026-12-16 · Development after beta.2.** The
[panel checks](VERIFICA_PANNELLO_IT.md#fase-22a) cover the guided and
classic interfaces. The [command matrix](MATRICE_COMANDI_IT.md#fase-22a)
maps user goals to the current controls. Preserve the published beta.2 tag.
The development manifest still carries its version.

- New proposals in the device and group editors require a fresh read
  when the setup marks the inventory as historical. Changing the selected
  group clears its draft name. The original card stays the return target.
- The Italian user guide has 22 chapters and eight synthetic screenshots.
  The service guide has 60 entries, 59 validated examples and a separate
  discussion of the internal light controller. Both PDFs include linked
  indexes. The portability suite pairs reviewed sources and outputs.
- Validation used local fixtures. There was no deployment, live Alexa
  operation or release in this phase. Keep the 21H installation as the
  last lab baseline until the next installation check.
- Both Python suites passed 1,116 tests with eight skips. The 16 browser
  suites include editor targeting, historical inventory and a contrast
  check in both themes. The documentation review checked 252 local links
  and rendered all 42 PDF pages. Hosted HACS and Hassfest jobs were not run.

## Phase 21H · First-use wording and feedback

**2026-12-16 · Development after beta.2.** See the
[walkthrough](VERIFICA_PANNELLO_IT.md#fase-21h) and
[service evidence](MATRICE_SERVIZI_14A_IT.md#fase-21h). Keep the guided
default and respect saved classic preferences. The changes are confined
to the panel, tests and documentation.

- Preserve the distinction between an absent count and zero, an uncertain
  request and a later location check, and a preview and a confirmed change.
  Bind restore previews to the selection and report. Never reuse inventory
  pages from another snapshot in the light wizard.
- Local checks passed 1,112 tests with eight skips and 15 browser suites.
  The new walkthrough covers 18 screens at each of three widths. The lab
  served the exact panel and accepted the three first-use reads through
  the browser. The extended check completed 22 steps with 13 optional
  steps unavailable, zero errors and zero blocks. No Alexa writes.
- A first-time human usability study and spoken Echo tests remain outside
  this walkthrough. Keep the published beta.2 package and PDFs separate
  from the development guide until release preparation.

## Phase 21G · Guided by default

**2026-12-16 · Development after beta.2.** See the
[comparison](VERIFICA_PANNELLO_IT.md#fase-21g) and
[service evidence](MATRICE_SERVIZI_14A_IT.md#fase-21g). Five tasks took
11 actions in the guided view and 15 in classic at both phone and desktop
widths. Keep both layouts and the existing per-browser preference. Only
an explicit classic choice overrides the guided default.

- Isolated Core 2026.12.2 served the exact panel built from the candidate.
  Verified all 54 files and the existing 60 service schemas with 252 fields.
  The first-use walkthrough used a separate empty report directory.
- A fresh mobile browser used a restricted local bridge to run the three
  live session, inventory and comparison requests through the panel.
  Checked report revisions, a device round trip, light simulation and
  activity. For the controlled layout comparison both views replayed the
  same responses at 1366 and 380 pixels. No changes were sent to Alexa.
- The extended check returned 22 successful steps and 13 unavailable
  optional steps, with zero errors and zero blocked steps. Unknown target
  states in an isolated installation limit voice predictions. Original
  options, reports and diagnostic entity IDs were verified afterwards.
- Local suites recorded 1,104 passes and eight skips. Fourteen separate
  browser suites used synthetic data, including keyboard navigation at
  320, 380 and 1366 pixels and uncertain requests followed by readback.
  The evidence for real writes and reversals remains in phase 21F.

**Next review.** Observe first-time users without coaching, especially
when discarding a draft, reversing a change or rechecking a room. This
decision is based on a walkthrough and automated tests. Human completion
rates and voice recognition have not been measured. Published packages
and PDFs remain at beta.2.

## Phase 21F · Live changes and reversals

**2026-12-15 · Development after beta.2.** The installed guided panel ran
two separate cycles against Alexa, each with a fresh virtual endpoint and
two temporary groups. See the [walkthrough](VERIFICA_PANNELLO_IT.md#fase-21f)
and [service evidence](MATRICE_SERVIZI_14A_IT.md#fase-21f).

- A headless browser loaded the exact panel from isolated Core 2026.12.2.
  A local bridge relayed authenticated requests and restricted writes to
  reviewed test objects. No mocked Alexa responses in these two cycles.
  A linked skill supplied the virtual endpoints. ASM administrative
  services created the groups and retired the test objects.
- The guided UI handled 16 confirmed proposals, 20 previewed writes
  and four cancellations across desktop and phone widths. Both moves
  in each cycle verified the destination before removing the source.
  Renaming a populated group and restoring its name preserved membership.
  Reversals used new proposals. No physical commands or automatic rollback.
- Three fresh inventories after each cleanup matched the original IDs,
  names, memberships and group structure. Options, reports, 19 diagnostic
  IDs, 54 installed files and 60 service schemas with 252 fields were checked.
  The extended workflow had 22 successful steps, 13 unavailable optional
  steps and no errors or blocks.
- Regression tests cover inconsistent member counts, duplicate rows,
  stale or missing refresh revisions and focus after a group review.
  Keep the paginated and single-page validation rules aligned.
  Across the two unittest suites, 1,100 passed and eight were skipped.
  Thirteen additional browser suites ran against synthetic data.

**Follow-up.** Phase 21G records the subsequent layout decision.

## Phase 21E · Review and confirmation

**2026-12-15 · Development after beta.2.** Classic is still the default.
Both layouts use the same focused queue, the same dispatch code and the
same execution permissions. The [Italian walkthrough](USO_QUOTIDIANO_IT.md#rinominare-o-spostare-un-dispositivo)
and [comparison](VERIFICA_PANNELLO_IT.md#fase-21e) describe the shorter flows.

- A valid preview opens an empty field. Exact `EXECUTE` opens access to
  the last review. Cancel is focused. The dialog lists excluded actions
  separately and orders additions before dependent removals. Keep the
  fresh destination check, one-use preview, plan binding, identity checks
  and expiry checks before and after the dialog and during dispatch.
- 1,096 passed and eight skipped across the two unittest suites. Seven
  rely on private fixtures omitted from the export and one needs POSIX
  permission behavior. Thirteen browser suites covered both layouts,
  small and large screens, mixed outcomes and interrupted reviews.
- Isolated Core 2026.12.2 served the expected panel. All 54 files matched.
  The 60 services and 252 fields were unchanged. Three unauthenticated
  requests were rejected. A real group rename preview returned `DRY_RUN`.
  A new inventory confirmed unchanged group IDs and names. The browser
  replay used a dummy ticket and verified cancellation without dispatch.
- The extended check returned 22 successful steps and 13 unavailable
  optional steps, with zero errors or blocks. Options, reports and entity
  IDs were restored or checked unchanged. No live Alexa writes, physical
  commands or deployments of generated YAML took place.

**Next review.** Observe new users explaining the expected effect, finding
a draft and distinguishing a completed move from an unverified destination.
Use dedicated test objects for a live write and recovery pass. Revisit
the default layout and refresh the PDFs before release.

## Phase 21D · First-use comparison

**2026-12-15 · Development after beta.2.** Classic remains the default.
The [walkthrough comparison](VERIFICA_PANNELLO_IT.md#fase-21d) records
the paths tested at 1366 and 380 pixels. Guided navigation shortened the
room simulation, pairing entry and activity lookup. Searching from Casa
removed the extra step needed to reach a device or prepare a move.

- Both editors now provide usable search fields. The card, editor, queue
  and result have explicit return paths. Cancelling leaves the proposal
  available and clears the typed confirmation.
- Inventory comparison needs distinct versions. Skipped checks, missing
  recovery sources and obsolete session results remain distinguishable.
  The light dialog retains per-bulb settings and rejects stale previews.
- Local suites ran 1,094 tests. 1,086 passed and eight were skipped
  (seven private fixtures and one platform permission check). Chromium
  runs included duplicate names, large inventories, all 61 command entries
  and a simulated destination write with no read-back confirmation.
- On isolated Core 2026.12.2, verified the 54 installed files, exact
  served HTML, three anonymous request denials and the unchanged schema
  for 60 services and 252 fields. Tested empty report storage with AMP
  already configured. Replayed the same authenticated snapshots in both
  layouts. The extended check returned 22 successful steps, 13 unavailable
  optional steps, zero errors and zero blocked steps. Restored options and
  verified the original reports and entity IDs.
- The lab lacks local bulbs. A synthetic pair produced all three YAML
  previews. No snippets were installed. Device writes and recovery were
  simulated. No live Alexa changes or physical commands in this phase.

**Next.** Observe first-time users completing the same tasks in alternating
order. Record wrong turns, requests for help and expected effects before
confirmation. Exercise writes on dedicated test objects before changing
the default. Refresh PDFs before publishing another release.

## Phase 21C · Optional guided navigation

**2026-12-15 · Development after beta.2.** The panel offers Casa,
Dispositivi, Stanze, Attività and Strumenti. Classic is still the initial
layout. The browser stores a layout preference. All 61 catalog entries,
including the two pairs of variants, reuse the existing dispatch path.
The same 60 services, 252 fields and execution boundaries remain in place.

- Local suites passed 1,074 tests and skipped eight. Seven depend on
  excluded private fixtures and one on platform file permissions.
  Chromium checks covered both layouts, a delayed second catalog page,
  nested rooms, device comparisons, the light wizard, activity, command
  routing and simulated writes on desktop and phone widths.
- Installed the 54-file build on isolated Core 2026.12.2 and verified
  the served HTML, authentication boundaries, options and report binding.
  Ran the extended workflow with 22 successful steps, 13 optional steps
  unavailable and no errors or blocked steps. Restored the original
  settings and verified the original reports and entity IDs.
- Compared the guided simulation's target sets with the voice report for
  each group and command family. All matched. Shared rules make this a
  consistency check only. No Echo command, physical actuation or cloud
  mutation was attempted. The lab has no local smart bulbs. A synthetic
  standard pair produced three YAML snippets, left uninstalled.
- See the [walkthrough](USO_QUOTIDIANO_IT.md#vista-guidata),
  [browser checks](VERIFICA_PANNELLO_IT.md#fase-21c) and
  [command map](MATRICE_COMANDI_IT.md#fase-21c). Screenshots use synthetic
  data. Keep real catalogs and test rig details out of source control.

The [21D comparison](VERIFICA_PANNELLO_IT.md#fase-21d) covers the automated
walkthrough. The human study remains open.

## Phase 21B · Guided first use and device comparison

**2026-12-15 · Development branch after beta.2.** The installed lab package
matched the 54-file build. The panel served by Core 2026.12.2 matched the
assembled HTML. The service count, 252 service fields and execution gates
are unchanged. Local suites passed 1,051 tests and skipped eight (seven
excluded lab fixtures and one platform permission check).

- Checked the native options form on an existing installation. Confirmed
  the account selector, collapsed advanced section, rejection of an unknown
  address and conflicting maps, and restoration using the earlier flat
  payload. The new-entry flow is covered by local tests. A fresh Amazon
  account login was outside this run.
- Fixed a lab-only discrepancy in the initial candidate by reading the
  value of Core's config entry enum. With an empty report directory and
  authenticated AMP, verified an explicit session check, inventory, audit
  and extended workflow. There were 22 successful steps and 13 optional
  steps without Alexa YAML. Original reports, settings and IDs were restored
  and verified. No changes were made to the Alexa account.
- Tested desktop and phone layouts with synthetic data. Replayed real
  responses in memory against the matching panel, with requests intercepted,
  to verify selection by entity ID, card display and return navigation.
  Keep all private data outside source control. The editor and queue
  mutation tests use simulated clients.
- See [first-use checks](VERIFICA_PANNELLO_IT.md#fase-21b) and
  [panel actions](MATRICE_COMANDI_IT.md#fase-21b). The following phase
  extends this workflow to rooms, lighting, activity and tools.

## Phase 21A · Unreleased changes after beta.2

On 2026-12-15 the candidate passed 1,038 local tests. Eight were skipped
(seven excluded lab fixtures and one platform permission check). Keep
the public domain, the 60 service schemas and the four queue operations
unchanged. See the [panel regression cases](VERIFICA_PANNELLO_IT.md#fase-21a)
and [service checks](MATRICE_SERVIZI_14A_IT.md#fase-21a).

- Synthetic browser checks covered the nine views at desktop and phone
  widths, full confirmation lists, draft isolation, the catalogue, the
  composite light wizard and paged device search. Mutation tests used
  simulated clients.
- A separate Core 2026.12.2 installation served the candidate panel after
  restart. All 54 installed files matched the package. Two authenticated
  runs verified inventory and room reads. The second completed all 22
  applicable checks, with 13 optional steps unavailable without Alexa YAML.
  Original reports, options and entity IDs were verified after restoration.
- The manifest and released PDFs still refer to beta.2. These development
  changes do not replace the published package. Refresh screenshots and
  PDFs when preparing the next release.

Phase 21B adds first-run guidance and expired-session tests. The three
main modes and nine views are retained for further testing in 21C and 21D.

## Published baseline

**2026-12-15 · Beta `0.1.0-beta.2`.** See the
[releases page](https://github.com/zampix1/alexa-surface-manager/releases)
for published files. Manual installation and the built-in Marketplace
were tested separately. Beta.2 includes the Marketplace layout fix
and the verified Matter controller changes described in phases 18A and 18B.

The [project history](../HISTORY.md) distinguishes the original prototype
from the independent public Git history. The canonical repository is
[`zampix1/alexa-surface-manager`](https://github.com/zampix1/alexa-surface-manager).
Its GitHub repository ID, public tags and integration domain are unchanged.
Use the canonical URL in new documentation and release metadata. Keep the
former public URL available for clients following redirects.

## What this tree contains

- Public source, synthetic tests, CI definitions, build tooling and documentation.
  Installation data, private operations logs and credentials are excluded.
- Independent initial Git tree. Import no prior Git objects, tags, references,
  configuration, CI artifacts or operational reports into this repository.
- The semantic model now checks only the shared Matter/Shelly package by
  default. Users with other wrappers should supply the complete list through
  `package_paths`. The domain, entity identities and 60 service names remain
  unchanged. The separate physical trial updated only the light controller.
- Public tests scan portable indicators, including the scanner source. Reviewed
  PDFs are pinned by digest. Inspect rendered text, annotations, action targets,
  metadata and embedded files before approving another PDF. Keep any local
  denylist outside the repository. Review all new content before sharing.

## Validation boundary

The integration suite runs against stubs. The repository suite covers
portability, privacy and deterministic packaging. Check the [panel review](VERIFICA_PANNELLO_IT.md)
and [panel command matrix](MATRICE_COMANDI_IT.md) for the separate synthetic
browser and backend review. No microphone, cloud adoption, actuator, or
end-to-end installation results are inferred from those runs.

The beta.1 run on Windows with Python 3.13 passed 1,001 tests with 8 skips
(945 integration cases and 64 repository cases). Seven require non-distributed
lab data or documents. One requires permission semantics unavailable on this
platform. Python compilation and the JavaScript syntax check passed.

The synthetic browser review covers nine views at both widths and checks
the catalog against all 59 user-facing services. The remaining service is for
configured light templates. The composite light wizard previews three YAML
fragments. Users still need to review and install the configuration.
Both reviewed PDF editions include the device editor and the latest safety checks.

## Verified in phases 11–13B

- Started from a clean HAOS 18.4 installation with Core 2026.12.2. Tested
  missing AMP, installed AMP 5.24.1 without an account and one authenticated
  account. Tested a manual install and a subsequent upgrade. All 51 packaged
  files on the test instance matched the locally built artifact.
- ASM-012. Compared administrator, standard and anonymous requests. The
  non-admin account could read diagnostic states, including aggregate counts,
  with only standard HA metadata. The detailed admin views remained restricted.
  Existing recorder history and backups were left intact.
- ASM-013. Disabling or removing the only entry without explicit YAML left
  no sidebar, services or diagnostic states. The shell and three handlers
  returned 404 to an administrator. Re-enabling and re-adding restored one
  panel, 60 services and the original 19 entity IDs without restarting Core.
- ASM-014/015. Switched to an empty report directory through the options
  flow. Confirmed a live session check before any repair plan, then a
  separate synthetic error with a zero count. Restored the original directory
  through the same flow. No manual reload was needed for any of the changes.
- A final read-only session check, inventory comparison and complete analysis
  succeeded. Optional YAML and bridge inputs were absent. Denied actions
  left reports unchanged. No writes to Alexa, voice commands or actuator tests
  were performed. YAML fallback and failed unload paths have synthetic coverage.

## Phase 14A · Service calls on the test instance

The [Italian service matrix](MATRICE_SERVIZI_14A_IT.md) covers the 60 services
on `caf3278` and all 252 form fields. The installed files matched the package.
The standard user received HTTP 401 on all 60 services. An unexpected field
was rejected in every schema. Admin calls produced 59 distinct JSON reports.
The internal controller emitted a failure event without a policy and again
with a synthetic binding and no registered Matter light. All 17 services
with an execution flag were called with execution disabled.

The second analysis completed 22 steps, with 13 optional steps unavailable
and zero errors. Separate fixtures exercised the optional paths. Two native
directives reached the simulation. No cloud changes or physical actions were
requested. The catalog structure, original report hashes and installed files
were unchanged. Temporary files, states and the binding were removed.

## Phase 14B · Fixes and installed regression tests

Rebuilt the candidate and upgraded the same test instance. Verified all 51
files, the 19 diagnostic entity IDs, the 60 services and the required flags
for all 252 form fields. Repeated the 60 calls and rejected both unexpected
fields and non-admin requests. The [matrix](MATRICE_SERVIZI_14A_IT.md#rilievi)
records the six fixes and how to reproduce them.

- ASM-016/017. The approval services require nonempty, explicit selections
  from the named source. Partial matches, duplicates and mixed batches fail
  as a unit. Regenerate plans created before this change. The optional
  filter on `apply_alexa_yaml_plan` still defaults to the plan's safe actions.
- ASM-018. Power-only changes, including in detailed legacy diffs, produce
  no structural drift. Replacing a child at constant count still raises it.
- ASM-019/020. The light controller returned HTTP 400 with a specific
  message for missing policy and for a non-Matter entity. Phase 18B later
  covered successful previews and commands on registered Matter bulbs.
  Form requirements agree with registered schemas.
- ASM-021. The cleanup planner rejected the audit and accepted its derived
  plan. An empty plan with a valid structure has a separate local test.

The test instance still lacks the default inputs for 13 optional steps.
The second analysis completed 22 steps without errors. Explicit fixtures
exercised the other paths. No cloud writes or physical tests were performed.

## Phase 14C · Writes and recovery

The [service matrix](MATRICE_SERVIZI_14A_IT.md#fase-14c) includes a repeat
of all 60 calls after the last registry fix. Checked the 51 installed files,
252 fields, permission denials, invalid fields, 59 report digests and
controller event. The standard test account was disabled again.

- ASM-022. REST and panel requests returned HTTP 400 for bad source hashes
  on 20, 38 and 58 and unsupported exclusions on 48. Both ordinary and
  physical repair plans were checked. The three readers parse the same
  bytes they hash.
- ASM-023. Changed three existing synthetic files through 16, 20 and 58.
  Verified the preview, missing confirmation, approved result, repeat with
  no change and manual recovery of each exact CRLF original. Pruned one
  disposable report with 07 and retained the newest.
- ASM-024. Applied an entity area with 50. Verified through the registry,
  restored it with 41 and rejected replay. Both the explicit override
  and inherited device state matter when validating the inverse operation.
- ASM-025. A real plan failed on the iterable device view in Core 2026.12.2.
  After the fix, 37 and 38 created a test floor and assigned one temporary
  area. A fresh plan skipped the existing assignment. Removed the temporary
  area and floor using HA registries and compared the full lists.
- On the authenticated test instance the panel API issued four distinct
  preview tokens for synthetic proposals against the current catalog. Each
  report matched its revision and one target. A changed plan returned 409.
  Verified that the original output directory was restored in memory and on
  disk. No live Alexa writes were requested.
- In an isolated process running the installed code with a fake cloud
  transport, verified all four queued changes, six rejected replays,
  changed proposal and target, and two reverse renames via 41. The
  real queue action reports and the reversible repair report have
  different formats. Keep these tests separate.

## Phase 14D · One live group rename

The [targeted retest](MATRICE_SERVIZI_14A_IT.md#fase-14d) used the same
51 installed files as 14C. Services 01 and 02 checked the inventory and
session. Services 37 and 38 planned, previewed and created one empty Alexa
group. A single operator-supplied proposal in an isolated report directory
went through 39. The panel JavaScript ran under Node.js with simulated UI
controls and the live panel API. Its normal queue checked the preview
and confirmed execution of 43. A new inventory verified the same masked
identifier, the requested name and no members or nested groups.

After another preview, 44 deleted only that empty group and returned the
expected identifier. Two new inventories matched the original endpoint
and group identities, names, memberships and hierarchy. Restored panel
options, removed test files and checked the original reports and installed
files by digest. No device commands or voice tests were involved.

## Phase 14E · ASM-026 fixed

The [group rename form](VERIFICA_PANNELLO_IT.md#fase-14e) sends the selected
group name, masked identity and proposed name to the panel action route.
The advisor reads the inventory again and creates a manual proposal. Review
uses the original queue, plan revision and single-use preview. Keep this
input scoped to the advisor request. The 60 service schemas are unchanged.
The separate autofix planner marks a valid group rename for manual review.
Automatic application skips it. Invalid or revoked proposals are blocked.

Verified the installed package against 51 hashes, checked the HA configuration
and rechecked 60 registered services and 19 diagnostics. Ran the installed
panel buttons with authenticated AMP through preview, checked the report
revision, cleared the queue and observed HTTP 409 for a name collision.
The original inventory structure, reports and options were preserved.
The 14E test made no Alexa writes. Chrome tests at 1366 and 380 pixels
used simulated cloud data with real panel handlers. Verified cancellation,
one confirmed rename per run, readback by identity and empty queue on reload.
The [matrix](MATRICE_SERVIZI_14A_IT.md#fase-14e) records these boundaries.

## Phase 14F · Virtual device on Alexa

The [targeted run](MATRICE_SERVIZI_14A_IT.md#fase-14f) used the same 51
installed files as 14E. An existing Smart Home skill published a single
in-memory virtual switch with a targeted event. The separate test instance
observed it through AMP. Account-wide discovery and the built-in adoption
workflow remain untested. No physical commands were issued.

The panel JavaScript ran in Node with simulated controls and live API calls.
Operator proposals went through 39. The queue executed six reviewed writes
across 42, 45 and 46. Selecting removal first still resulted in addition,
an inventory read confirming both memberships, then removal. Independent
reads confirmed the destination alone, later no membership and finally the
original name. The offline regression also covers a missing destination.

After separate previews and confirmations, 44 deleted both empty groups
and 47 removed the test endpoint. Three distinct inventories matched the
original identities, names, memberships and hierarchy. Verify report files
and revisions when correlating events from both the panel and direct calls.
We restored panel options, removed temporary files and checked the original
reports, installed files, services and diagnostics. All four queue operation
types now have live coverage across 14D and 14F.

## Phase 14G · Direct device management

The [installed panel](VERIFICA_PANNELLO_IT.md#fase-14g) prepares one
operation at a time. The panel-only `device_change` request belongs to
the rename advisor or room membership editor. The generated report
contains the masked selection. Preview and execution reconstruct the
permitted action from fresh inventory and retain the original account,
user, revision and target checks. The REMOVE step of a move requires both
memberships. An isolated removal has different semantics.

We checked 51 installed hashes, 60 schemas, 252 fields and 19 diagnostics
on the test instance. The [live cycle](MATRICE_SERVIZI_14A_IT.md#fase-14g)
used Chrome with a restricted transport to the installed panel and real
API. It covered cancellation, rename, add, move, remove, restore, readback
and reload. An earlier interrupted test run required a separate verified
name restoration. Five invalid proposals returned HTTP 409. Three final
inventories matched the original catalog structure. The original options
and reports were preserved. No hardware commands or microphone tests.

Synthetic Chrome runs at 1366 and 380 pixels also covered conflicts after
preview and missing destination membership. Automated regression tests
cover the panel, backend request guards and readback. In 14G the editor
required complete lists within the initial response.

## Phase 14H · Inventory pages and duplicate names

The administrator-only `panel-data` endpoint supports zero-based
`inventory_page` with `file` and `revision`. Ordinary report sections
remain capped. Each compact page is derived from the latest complete
inventory and exposes only the fields needed for identification and
membership checks. The browser checks the page sequence, report identity,
list lengths, unique masks, membership pairs and group totals. Echo members
may be absent from the smart-home device list. The editor and queue use
the complete inventory. Search and paging through results are local.

Names and aliases are grouped for review independently of exact write
selectors. An exact HA entity ID takes precedence in search. Devices that
cannot be selected uniquely stay disabled. Renames still require the
existing preview and confirmation. No automatic merges or deletions.

The [installed test](MATRICE_SERVIZI_14A_IT.md#fase-14h) used a synthetic
inventory of 604 devices, 525 groups and 523 memberships. Chrome read three
API pages, traversed 13 result pages and checked two actionable and two
blocked homonyms. A separate 608-device simulation covered edits, stale
pages and rejected writes at both widths. These large catalogs were synthetic.

The authenticated catalog fit one API page and spanned multiple result
pages. Chrome used the installed editor through a restricted transport.
We checked navigation, filters, cancellation, five confirmations, six
previewed writes, intermediate membership, final readbacks and reload.
Five invalid proposals returned HTTP 409. The two empty groups and the
virtual device were removed. Three subsequent inventories matched the
original structure. We verified the original reports, options, 51 runtime
files, 19 diagnostics and the schemas for 60 services with 252 fields.
No existing device was edited or actuated. No voice commands were tested.

## Phases 14I, 14L, 15 and 16

See the [beta matrix](MATRICE_SERVIZI_14A_IT.md#beta-1) and the
[browser checks](VERIFICA_PANNELLO_IT.md#fase-15). The two generated
light templates ran inside an isolated HA Core process using simulated
relay and bulb services. A separate integrated test exercised service 59
with a simulated Matter client. The repair planner now treats opposite
correction directions as alternatives. Regenerate older plans before use.

The clean configuration flow, duplicate rejection, unload, reload and
removal ran in an isolated configuration on the test host. The upgraded
instance matched all 53 files including local brand assets. We checked
the 60 schemas, 252 fields, 19 diagnostics and the authenticated workflow
with 22 successful steps and 13 unavailable optional steps. No errors.
We restored the original report directory and options. No physical commands
or changes to existing Alexa devices were part of this run.

## Phase 18A · Marketplace installation and update

See the [installation contract](INSTALLATION_CONTRACT.md#marketplace)
and [test matrix](MATRICE_SERVIZI_14A_IT.md#fase-18a). On Core 2026.12.2
the Marketplace recognized the custom repository as an integration.
Enabling prereleases exposed the beta tag in place of a short branch SHA.
The Marketplace install command downloaded revision `0fdac9f` to an
empty component directory with the HA entry retained. After a Core restart
the update entity was on. We selected **Update** and confirmed the beta
in the real Marketplace browser dialog. After the second restart and
refresh, the update entity was off with `0.1.0-beta.1` installed and
available. The same ASM entry, options, report digest, diagnostic IDs and
service schemas survived both restarts.

The original tag installs 53 runtime files and 98 test files through
Marketplace. In the new tree, tests and fixtures live in `tests/integration/`.
The repository suite compares the entire tracked component tree with the
manual ZIP. A temporary directory on the test host passed native Marketplace
extraction and manifest checks with the same 53 runtime hashes. We archived
only the matching test files outside the installed directory, verified the
remaining hashes and repeated clean setup, duplicate rejection, unload,
setup and removal in an isolated Core. No Alexa writes were involved.
The lab update subscription remains configured for prereleases.

Run both test commands in [CONTRIBUTING.md](../CONTRIBUTING.md). The new
package regression brings the local run to 945 integration and 65 repository
cases, with 1,002 passing and eight skipped. The beta.1 tag retains
the original layout. Beta.2 is the first tag targeting the new layout.

## Phase 18B · Matter lights with switched power

The [hardware matrix](MATRICE_SERVIZI_14A_IT.md#fase-18b) covers two
existing verified-mode template bindings on a separate Core 2026.12.1
installation. Each template called the ASM service for a dedicated relay
and Matter bulb. The original controller on disk predated the clean
repository version. One of 26 initial requests returned HTTP 500 after
switching from white to saturated blue. A separate node read confirmed
the requested saturation without another command.

The controller now allows one additional RGB/HS sample inside the
existing settlement window. It retains pending readiness per physical
pair across failed, cancelled and superseded startups, and rejects
invalid or excessively rounded minimum brightness feedback.

After updating just the controller and restarting Core, both service
previews succeeded and both white-to-blue transitions matched fresh node
reads. One cold start still reported the previous brightness. Two further
cold starts succeeded with independent reads. The failed request lacked
that independent sample, so the cause remains unconfirmed. When a level
is requested after power restoration, the follow-up change checks both
OnOff and CurrentLevel before writing and allows a second level sample
if feedback disagrees. A persistent mismatch still fails.

We deployed only `master_control.py` from `65289a0` to the same hardware
installation. Both template bindings and the 60 services were present
after Core restarted. Both cold starts reported the requested HA level
of 40. Separate node interviews returned a raw Matter level of 41.
All 26 commands in this final run matched the service events and HA
states, including both power cycles. Ten independent node reads covered
startup, maximum and minimum levels, saturated blue and power restoration.
Both relays ended off at zero watts. The raw bulb state can still be
cached after the relay cuts power. These observations do not establish
how often the internal retry ran.

Tests use synthetic states, including interrupted requests and persistent
mismatches. The two suites cover 956 integration and 65 repository cases,
with 1,013 passing and eight skipped. No public release was changed.

## Further verification

1. If a suitable test account becomes available, repeat the full workflow
   with more than 250 real rows in one list. Further live writes require dedicated targets and
   authorization. Keep expired tickets and changed cloud IDs in simulation.
2. Verify a fresh installation from generated templates, the separate
   script-backed mode and other Matter models. The existing physical
   bindings do not test wizard installation or voice interpretation.
3. Recheck ambiguous area plans, roomless and retired endpoints, Echo context,
   controller capabilities, helper prerequisites and private discovery failures.
   Label unsupported features explicitly. Never infer adoption from an accepted
   event, or physical action from a simulated voice request.
4. On the next release, check update detection without a restart.
   The test instance detected beta.2 after a restart with beta.1 installed
   and prereleases enabled. After updating and restarting, all 53 files
   matched the published ZIP. Old test files had already been moved out
   before the upgrade, so automatic removal remains unverified. Standalone
   HACS on older Core versions remains untested.
