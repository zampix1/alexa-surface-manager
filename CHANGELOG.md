# Changelog

## 0.2.0 · 2027-01-01 · Stable

[Release notes](docs/RELEASE_NOTES_0.2.0.md) · [Upgrade checklist](MIGRATION.md)

- **Upgrading from 0.1.0** — Keep the configuration entry. ASM starts in
  local mode. Use Reconfigure to link Amazon separately. Alexa Media
  Player is optional. ASM declares `alexapy>=1.40.0,<1.43.0` directly.
- Apply proposed HA configuration changes by hand. ASM no longer rewrites
  user YAML or requests targeted adoption. Policy writes are limited to
  `ignore.yaml` and `semantic_devices.yaml` under `alexa_surface_manager/`.
- Composite lights use standard Home Assistant actions and reported states.
  Report lookup and file operations run in executor jobs.
- **Since 0.2.0-beta.1** — Casa identifies previous-session readings,
  prevents duplicate analyses and shows the outcome by the button. Report
  navigation, touch search and recovery after a failed read are improved.
  The panel follows the HA light or dark setting and keeps text labels
  beside the new navigation icons.
- Avoid loading modules from disk on the event loop during the first
  physical repair plan and cleanup after an early setup failure.

## 0.2.0-beta.1 · 2027-01-01 · Pre-release

[Release notes](docs/RELEASE_NOTES_0.2.0-beta.1.md) · [Upgrade checklist](MIGRATION.md#upgrading-from-010)

- Updated the illustrated guide, service reference and panel help for
  independent sign-in, local device filters and manual YAML changes.
- ASM signs in to Amazon independently. Existing installations start in
  local mode. Use **Reconfigure** on the existing entry to link Amazon.
  ASM never imports a login or cookies from Alexa Media Player (AMP).
- The manifest now accepts `alexapy>=1.40.0,<1.43.0`. Home Assistant can
  satisfy both integrations with the version required by AMP 5.24.1 or
  5.27.2. AMP remains optional. ASM waits until the first Amazon request
  or sign-in to load the library, so an AMP upgrade can finish installing
  its version first. Diagnostics show the version loaded in memory.
- Open ASM from the HA sidebar. It uses the current HA session through
  the frontend API. Switching users discards the old panel. Reloading ASM
  stops pending light commands and invalidates the old Amazon session.
- The device filter and detail card now use the same local Home Assistant
  status. An Alexa reference alone no longer counts as a found entity.
  Missing, unavailable, unverified and unlinked devices have separate filters.
- The panel scans the report folder once per load. ASM rejects reports
  under `www`. Move old public reports yourself and choose a private folder.
  Incomplete policy previews block writes. Generating a policy again
  preserves light identifiers and notes.
- Changing the report directory after an upgrade from the default folder
  keeps existing policy files in use. A previously customized folder still
  requires review. Cloud reads without a linked account now return a
  setup error and the panel directs users to Amazon sign-in.
- If Amazon does not confirm cleanup of a replaced or unused sign-in,
  ASM now logs a warning without exposing account details. Reloading ASM
  preserves the registration. Removing the entry requests deregistration.
- Light control uses Home Assistant actions and reported states only,
  including Matter bulbs. Check physical behavior after power restoration.
  The targeted Alexa adoption operation has been removed. Rebuild old plans.
- **Breaking change.** `apply_alexa_yaml_plan` is a comparison only.
  Review the lines and edit the file yourself. Executing a plan that removes
  a YAML room mapping is blocked before any action runs.
- After switching power on, ASM allows up to two minutes for a Matter
  light to reconnect and start reporting. A newer valid off request takes
  precedence. A new power cycle invalidates outstanding feedback.
- When switching from white to a saturated color on a compatible Matter
  bulb, ASM can send one equivalent XY command. It still checks the
  original color and brightness against a new Home Assistant report.
- New controller templates leave brightness unknown while HA has no
  reading. Existing user templates and legacy scripts are unchanged.
- The only policy destinations are `alexa_surface_manager/ignore.yaml` and
  `alexa_surface_manager/semantic_devices.yaml` under the configuration folder.
  Review any custom locations and copy the intended files by hand. Changing
  the report directory no longer moves the policy location.
- Report discovery and disk access run outside the Home Assistant event loop.
  Cleanup is limited to recognized, timestamped reports under
  `alexa_surface_manager/`. Other report folders support previews only.
- An HTTP success without a valid device list fails the session check.
  Session reports preserve error categories and omit provider messages.

## 0.1.0 · 2026-12-28

[GitHub release](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.1.0) · [Installation](README.md#installation) · [Checksums](https://github.com/zampix1/alexa-surface-manager/releases/download/0.1.0/SHA256SUMS.txt)

First regular release, prepared from [beta.3](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.1.0-beta.3).
The integration code, panel, 60 services, 253 fields and confirmation
rules are unchanged. Only the version in the manifest and this release's
entry in the bundled changelog differ inside the installation package.

- **From beta.3** keep the existing configuration, light templates and
  room mappings. No migration or rediscovery is required.
- **From beta.1 or beta.2** read the [beta.3 changes](#010-beta3--2026-12-26)
  for the guided panel, recovery checks and composite light controls.
- **Installation** follows the [regular release channel](README.md#marketplace-hacs).
  Choose `0.1.0` with prereleases disabled. Back up
  Home Assistant, use your existing installation method, restart and
  refresh the inventory in **Casa**.

The [public download check](docs/AI_HANDOFF.md#phase-25c--public-release)
verified the ZIP, both Italian PDFs and their checksums. With prereleases
disabled, Marketplace selected 0.1.0 for a [clean install and an upgrade
from beta.3](docs/MATRICE_SERVIZI_14A_IT.md#fase-25d).

## 0.1.0-beta.3 · 2026-12-26

[GitHub prerelease](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.1.0-beta.3) · [Installation](README.md#installation) · [Checksums](https://github.com/zampix1/alexa-surface-manager/releases/download/0.1.0-beta.3/SHA256SUMS.txt)

Start with **Casa** to compare Alexa and Home Assistant, then search for
a device or simulate a room command. The classic interface remains available.
Review changes in the queue and check the recorded outcome before retrying.
Composite lights can now show why an offline bulb may simply have no power.

If Home Assistant does not answer, retry opening the panel in place. If a
device change loses its reply, check the current name or room without
resending the change. The original uncertain outcome remains visible.

Upgrading preserves the integration entry and existing light templates.
Back up Home Assistant before installation. Review the
[light migration steps](docs/USO_QUOTIDIANO_IT.md#migrare-una-luce-già-presente-senza-accenderla)
before opting into new controls. The published beta.2 is still available.

### Phase 24D

- Add the **Other ecosystems** category to the integration manifest.
- Check committed changes for whitespace errors in GitHub Actions,
  including pushes that contain several commits.

### Phase 24B

- Keep literal room names from beta.2 when saving the new options form.
  Leading and trailing spaces in existing names used to disappear, which
  could change an assignment or prevent saving distinct areas. A change
  to the JSON map alone now works with these prefilled rows too.

### Phase 24A

- Both verified controllers stop before turn-on when the relay is
  unavailable or its state is estimated or restored. Check the relay in
  HA before retrying. Power-off remains possible for a valid binding.
- Align validation and control of the declared bulb integration. A
  malformed entry in the same policy file can prevent light control.
  Run `validate_semantic_policy` and correct the file before retrying.
- Keep the refresh button on a previously visible light card when the
  binding disappears. Keep composite lights out of bulb preselection.
- Separate external devices from Home Assistant devices that share an
  entity ID in guided findings, the source filter and composite light checks.
- Update both Italian guides, the service reference and illustrated PDFs.

### Phase 23H

- Show relay power, the latest observed bulb report and its time in
  **Dispositivi** and on the matching Home Assistant device card. The
  panel distinguishes estimates and waits for a new report after power
  returns. Refresh is read-only. Existing templates and services are unchanged.

### Phase 23G

- New HA state and verified Matter light templates use the nearest
  supported white temperature when a request falls outside the bulb's
  reported range. This also covers legacy mired inputs. Existing YAML
  requires a [manual update](docs/USO_QUOTIDIANO_IT.md#quando-il-bianco-richiesto-supera-i-limiti-della-lampadina).
  Direct service checks and script-based actions are unchanged.

### Phase 23E

- Keep the bulb's exact white temperature and slider limits in new
  `ha_state` templates. A 6500 K upper limit previously appeared as
  6493 K after conversion through whole mireds. Existing YAML is unchanged.
  See the [upgrade instructions](docs/USO_QUOTIDIANO_IT.md#verifica-tramite-home-assistant).

### Phase 23D

- Add an optional HA state controller for a relay and a registered
  non-Matter bulb. Choose `ha_state` in the creation plan or use the
  guided light dialog. The generated policy records the bulb integration.
- Check relay power, wait for the bulb to reconnect and verify requested
  settings together against new HA reports. Do not retry commands on a
  timeout. HA reports can be optimistic.
- Select brightness and white temperature to omit unwanted color controls.
  Existing Matter bindings and script templates retain their behavior.
  No migration runs on installation.

### Phase 22C

- Close a pending confirmation when another tab changes the draft.
  Reloading during submission warns that Alexa may have received the
  change. Check the device before making a new request.
- Reject overlapping administrative writes and invalidate equivalent
  previews on use. A room move still requires a verified addition before
  removal. Distinguish a busy service, an expired session and a lost reply.
- Ignore out-of-order panel reads and publish complete reports under
  distinct names when multiple requests finish in the same second.

### Phase 22B

- Check the manual ZIP against the Git archive of a chosen revision,
  including file contents. Run this comparison in the test workflow.
- Clarify when an Alexa Media Player account is needed and how to
  distinguish the published beta.2 from development builds.
- Record [Marketplace install, upgrade and recovery checks](docs/MATRICE_SERVIZI_14A_IT.md#fase-22b)
  and [browser migration and repeated clicks](docs/VERIFICA_PANNELLO_IT.md#fase-22b).
  Runtime files are unchanged from phase 22A.

### Phase 22A

- Refresh all five panel screenshots and illustrate first use, the device
  card and activity. Follow a reading lamp from one room to another.
- Update both Italian manuals and PDFs, the daily guide and command map.
  The service reference indexes all 60 services and includes 59 examples.
- Keep saved inventories readable after a restart or account switch.
  Refresh before drafting device changes or renaming a group.
- Clear the proposed name when selecting a different group, focus the
  operation on entry from a card and clarify where the back button leads.
- Improve light-theme contrast for inline code, status labels and tables.
  Add checks for stale selections, screenshot contents, PDF sources and
  documented examples against the registered service schemas.

### Phase 21H

- Explain what each tool does, what it needs and when it only simulates
  an operation. Search also recognizes earlier names and common terms.
- Open the requested configuration or compatibility report directly.
  Distinguish missing counts from reported zeros in the report summary.
- Clear room predictions when their source changes. Identify speakers and
  explain why devices are included, excluded or still unclassified.
- Reopen the latest queue result and distinguish a later room check from
  the initial request. Ignore late restore previews for a different report.
- Check later inventory pages when pairing a relay with a bulb. Warn when
  the device list is incomplete and explain what still needs installing.

### Phase 21G

- Start in the guided view unless this browser explicitly chose classic.
  Keep both layouts available, including when storage is disabled.
- Explain the first read and room comparison separately from the optional
  full analysis. Defer empty report controls until there is data to inspect.
- Show how to reverse a verified change. Separate the last result from
  drafts and show a fresh room observation alongside the original uncertain
  receipt. A recheck cannot replay a write.
- Improve the navigation fit on small phones and test first use by keyboard.
  No service, permission or confirmation changes.

### Phase 21F

- Check membership counts and duplicate entries in small inventories
  with the same rules used for paginated data. Inconsistent data can no
  longer verify a direct change or authorize the removal step of a move.
- Require the revision returned by the refresh when checking a group
  rename or a destination membership. Focus the visible group result
  after review and keep cancellation feedback accessible.
- Document how to reverse direct changes and how to verify the result
  in the guided view. The service schemas and execution permissions are unchanged.

### Phase 21E

- Both layouts now show the selected device, the requested change and
  the next step together. Resume a pending review or return to all plans.
- A valid preview opens an empty confirmation field. Entering `EXECUTE`
  enables a separate review, with cancel focused by default. The dialog
  lists operations in execution order and separates excluded items.
- Moves show both steps. ASM still checks the destination before removing
  the previous membership. No service schema or execution permissions changed.

### Phase 21D

- Search directly from Casa, return to a device card before review and
  bring the queue outcome back into focus after preview or cancellation.
- Fix the narrow search field in both editors and wrap long history
  values on mobile. Keep classic as the default during evaluation.
- Require two distinct inventory versions for comparison, preserve the
  selected pair across refreshes and distinguish skipped checks from
  verified results. Surface saved differences and outdated reads.
- Remember feature and template choices per bulb while the dialog is
  open. Discard previews that no longer match the proposed light.
- Document the [comparison and remaining field tests](docs/VERIFICA_PANNELLO_IT.md#fase-21d).

### Phase 21C

- Add an optional five-destination layout. Keep the classic view as the
  initial default and remember the choice locally when storage is available.
- Compare devices sharing names or aliases and filter by Alexa type and
  presence of an HA reference. Return from a device card to the same room.
- Trace nested Alexa groups, voice assistants and HA area and floor context.
  Estimate targets for five command families using the voice report rules.
- Select local light components, inspect brightness, white temperature and
  color modes, and check script and Matter requirements before YAML preview.
- Group activity by outcome and link to report comparison, export, recovery
  and cleanup previews. Index all 61 catalog entries by task and previous
  labels. Opening an index entry leaves execution to the existing controls.
- Keep all service schemas, approval checks and the internal controller
  unchanged. The panel now stores its JavaScript as readable source lines.

### Phase 21B

- Suggest an eligible Alexa Media Player account during setup. Group report
  paths and area-to-room mapping under **Advanced**. Accept rows or JSON,
  reject conflicting edits and preserve existing flat client submissions.
- Guide the first inventory read and Home Assistant comparison separately.
  Distinguish missing accounts, expired sessions, request limits and reports
  from an earlier runtime. Read Core's config entry state using its enum value.
- List all Alexa devices by default. Search across names, aliases, rooms,
  manufacturer, type and HA entity ID. Filter for review and restore the
  page, keyboard focus and scroll position when returning from a device.
- Compare Alexa categories, declared capabilities and group membership with
  current Home Assistant registry data. Open the existing editor only for
  eligible identities and keep confirmation in the queue.

### Phase 21A

- Separate visible proposals from all filtered proposals, show every target
  before confirmation and keep unrelated drafts out of a single review.
- Expire stale previews in the panel. Treat a room move as one outcome,
  verify the destination before removing the source and flag uncertain results.
- Distinguish missing and incomplete inventories from a verified zero. Restore
  the compatibility counts and paginate all loaded history, newest first.
- Find devices without reported issues, review room counts after a refresh,
  and distinguish simulations, plan generation and exports in the catalogue.
- Validate the Alexa Media Player account during setup and in options. Add
  Italian setup translations. The integration domain and service schemas stay
  unchanged. See the [panel verification record](docs/VERIFICA_PANNELLO_IT.md#fase-21a).

## 0.1.0-beta.2 · 2026-12-15

- Recheck Matter hue and saturation once if they still disagree after
  leaving white mode. The controller keeps the original verification
  deadline and sends no extra light command.
- Require a fresh readiness check after interrupted power recovery.
  When brightness is requested on startup, check both power and level
  before writing and resample a stale level once. Reject invalid brightness
  feedback and tighten the tolerance near minimum.
- Move synthetic tests and fixtures outside the integration directory.
  The Marketplace installs this whole directory, including 98 test files
  in the original beta tag. The new source layout and the manual ZIP now
  ship the same runtime files. The beta.1 tag and ZIP are unchanged.
- Update both Italian guides, including Marketplace upgrades and how to
  verify the light after power returns. The domain, service schemas and
  configuration entry are unchanged.

## 0.1.0-beta.1 · 2026-12-15

First public beta for manual installation. Use a single Alexa Media Player
account and review every proposed change.

### Composite lights and room safety

- Check the relay and bulb together after a command. Report partial
  shutdown if the bulb cannot be reached. Check the advertised modes
  and white temperature range before sending a Matter command.
- Warn about missing helper scripts. Verified templates use the bulb's
  temperature limits when available.
- Treat ambiguous room names and conflicting area corrections as unsafe.
  Regenerate previous repair plans and select the intended direction.
- Refresh the Italian guides and include local integration icons.

### Included

- Home Assistant configuration flow, administrator panel and local reports.
- Alexa Media Player session checks, device inventory, snapshot comparisons
  and voice-target analysis.
- Room and group comparisons, reviewed membership edits, optional YAML
  exposure plans and device policies.
- Discovery previews and optional targeted adoption through a configured
  Home Assistant Smart Home skill.
- A catalog of 60 services, including an internal controller for explicitly
  configured Matter light and power relay pairs.

### Reviewed actions and optional inputs

- Bound the four executable panel operations to fresh previews. Added
  active-admin checks for user service calls and unique AMP selection.
- Correlated reports to individual requests and distinguished simulated,
  blocked, failed, skipped, partial and unverified outcomes.
- Kept room and inventory summaries available without optional Alexa YAML.
  Reviewed service form fields and validated the native state report input.

### Guided panel and documentation

- Linked proposals to their target and queue. Open the appropriate input
  form when a skill ID, selection or report is required.
- Consolidated navigation and removed repeated counters from the mobile
  header. The catalog distinguishes actions from informational cards.
- Added a relay and bulb wizard with capability selection, script and
  Matter modes, and separate previews for the light, semantic relationship
  and Alexa exposure. Installation remains manual.
- Updated the Italian guides and reviewed both PDF editions. Recorded the
  synthetic browser checks separately from the original audit.

### Diagnostic privacy and lifecycle

- ASM-012 removes report paths, output directories and detailed attributes
  from entity states. Administrators retain the report details in the panel.
- ASM-013 removes services and the sidebar when no active configuration remains.
  Retained routes return HTTP 404 until setup runs again. Explicit YAML can
  resume when a config entry is removed. Existing reports are preserved.
- ASM-014 derives each diagnostic state from its own source. Session status
  can show success or failure before a repair plan exists.
- ASM-015 reloads changed options and invalidates previews from the old client.
- Verified a clean manual installation and a subsequent upgrade on a separate
  Home Assistant instance. Tested role checks, read-only inventory, removal,
  immediate reinstallation and automatic option changes.

### Phase 14H large inventories and duplicate names

- Device and group editors can read more than 250 devices, groups or
  memberships. The panel checks each page against the same report revision
  before enabling edits. A partial response cannot authorize removal.
- Search all pages by name, alias, manufacturer, room or HA entity ID.
  Exact IDs take priority. Filter room choices and larger group lists.
- Review shared names and aliases with **Solo nomi duplicati**. Check
  the entity and room, rename one device and verify it after refresh.
  The panel disables choices that cannot identify a unique device.
- See the [test matrix](docs/MATRICE_SERVIZI_14A_IT.md#fase-14h) for
  separate synthetic inventories and live virtual-device checks.

### Phase 14G direct device management

- Added **Risolvi → Gestisci un dispositivo Alexa**. Search by name or
  room, see current assignments and prepare a rename, addition, move or
  removal. The panel verifies the result against a new inventory.
- Require a unique device, current group identities and matching memberships
  at preview and execution. Both rooms must contain the device before the
  removal step of a move. Existing HA service fields are unchanged.
- Verified the installed panel with a temporary virtual device and two
  temporary groups. The [matrix](docs/MATRICE_SERVIZI_14A_IT.md#fase-14g)
  documents the live checks, rejected requests and recovery.

### Phase 14F virtual device and room changes

- Verified endpoint renaming, addition and removal through the panel queue
  on Alexa. The queue confirmed the destination before removing the source.
  ASM removed both temporary groups and the restored virtual device.
  Three subsequent inventories matched the original catalog structure.
- Added offline coverage for the full cycle and for an accepted addition
  missing from the next inventory. The latter preserves the original
  membership. No changes to the installed component in this phase.

### Phase 14E group rename proposals

- Fixed ASM-026. Prepare a group rename in **Risolvi** and review the old
  and new names in the queue. Technical names can also produce a suggestion.
  The autofix planner retains mandatory manual review and blocks invalid
  proposals. Automatic application skips group renames.
- Recheck availability, group identity and inventory completeness. Verify
  the name on the same group after execution. The [test matrix](docs/MATRICE_SERVIZI_14A_IT.md#fase-14e)
  separates authenticated previews from simulated writes.

### Phase 14D live Alexa group test

- Created an empty group with a reviewed repair plan. Ran the panel queue
  preview and execution against Alexa, verified the new name on the same
  group and deleted it with a separate confirmation. Two inventories
  matched the original catalog. Updated the [matrix](docs/MATRICE_SERVIZI_14A_IT.md#fase-14d).
- Recorded ASM-026. The rename required a manual proposal and the planner
  marked it as unsupported even though the queue succeeded. No runtime
  changes in this phase.

### Phase 14C writes and recovery

- ASM-022. A mismatched source hash for YAML, policy or repair plans and a
  nonempty `ignore_path` on room sync now produce HTTP 400. The panel
  forwards explicit hashes on those three previews. Validation and parsing
  use the same bytes, including ordinary repair plans.
- ASM-023. Each change to an existing protected file creates a unique
  backup. ASM verifies the original bytes, including CRLF line endings.
  Recovery from these backups remains manual.
- ASM-024. Rollback of an entity area assigned by the suggestions service
  checks the recorded target, area and inherited device state. It skips
  stale or incomplete evidence and verifies the restored state.
- ASM-025. Physical plans now read the iterable device registry exposed by
  Core 2026.12.2. Invalid or repeated device IDs stop the plan.
- Repeated the [service matrix](docs/MATRICE_SERVIZI_14A_IT.md) on a
  separate installation. Exercised local writes and recovery there.
  Tested the four queued mutations and two reverse renames offline.

### Phase 14B service fixes

- ASM-016 and ASM-017 require explicit, nonempty selections for policy and
  YAML approvals. Each selection must match its source. A single foreign,
  altered, ambiguous or blocked item rejects the batch. Review saved direct
  callers and regenerate old approval plans before applying them.
- ASM-018 separates group power and device counts from structural changes.
  Swapping a child group is detected even if the group count stays the same.
- ASM-019 reports missing light configuration and unregistered Matter lights
  as actionable validation errors before sending a command.
- ASM-020 aligns the HA form requirements for YAML actions, policy entries
  and deletion previews. Execution still requires the current name.
- ASM-021 rejects incompatible input to the YAML cleanup planner. A valid
  plan with no actions remains a valid result.
- Updated the [test matrix](docs/MATRICE_SERVIZI_14A_IT.md) and Italian
  reference after testing the new package on a separate Home Assistant instance.

### Phase 14A service review

- Documented direct calls to all 60 registered services, including rejection
  for a standard user and for unexpected fields. The [matrix](docs/MATRICE_SERVIZI_14A_IT.md)
  records 59 verified reports and one blocked internal light controller.
- Updated the Italian service reference and its PDF with explicit policy
  selection and YAML review guidance. Added a test matching matrix rows and
  form fields to the service catalog.
- Recorded six findings for phase 14B. Phase 14A excluded cloud writes
  and physical control.

### Before testing

Use a single authenticated Alexa Media Player account. Group discovery can fail. Read the [known limits](README.md#known-limits)
and [support scope](SUPPORT.md) before making changes.
