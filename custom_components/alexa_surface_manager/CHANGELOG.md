# Changelog

## 0.2.0 · 2027-01-01 · Stable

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

## 0.1.0

- First regular release with the same integration code, panel, service
  schemas and confirmation rules as 0.1.0-beta.3.
- Keep your existing configuration and light templates. Restart Home
  Assistant after upgrading and refresh the inventory in **Casa**.

## 0.1.0-beta.3 · Candidate

- Retry opening the panel after a failed read. A failed inventory read
  prompts a session check on the next explicit attempt.
- Keep interrupted-send warnings across reloads. Check a device again
  without repeating the change or replacing an uncertain receipt.

- Preserve exact room names imported from beta.2 when saving options.
  Previously, trimming a prefilled row could change a match or cause
  two different area names to be rejected as duplicates.
- Check the declared bulb integration and reject malformed bindings.
  Both verified controllers need reliable relay feedback before turn-on.
  An unavailable, restored or estimated relay state cannot confirm power.
  Check the relay in HA before retrying.

- Start in Casa, search the catalog, compare devices, simulate a room
  command and review pending changes. The classic layout remains available.
- Check the destination before removing a previous room assignment.
  Recheck interrupted submissions and reject overlapping administrative writes.
- Distinguish a switched-off supply from the last bulb reading. Refresh
  local Home Assistant states without sending a command.
- Adjust white presets to the reported bulb limits in newly generated
  HA state and verified Matter templates. Existing YAML is unchanged.

- Add optional HA state feedback to the composite light wizard and
  controller. Existing lights keep their configured behavior. A generic
  binding must explicitly name the registered bulb integration.

## 0.1.0-beta.2

- Check power and brightness together on Matter reconnection. Recheck
  stale startup brightness or RGB/HS feedback without repeating the command.
- Preserve the startup check when another command interrupts recovery.
  Reject invalid brightness levels and tighten the tolerance near minimum.
- Keep synthetic tests outside the directory installed by Marketplace.
  Existing configuration entries and all 60 service schemas are unchanged.

## 0.1.0-beta.1

- Search paged device and room inventories, identify shared names and
  review one device change at a time. Verify both memberships before removing
  the old assignment in a move.
- Check power, brightness, color and temperature feedback before reporting
  success. Surface missing helper scripts in the standard template plan.
- Protect ambiguous room assignments and include local brand icons.

### Diagnostic privacy and lifecycle

- Remove report paths and detailed attributes from all diagnostic entities.
  Evaluate each state against its source report, including before the first
  repair plan.
- Apply options via a config entry reload and expire old previews. Detach
  services and the sidebar and disable the retained HTTP routes when no
  active configuration remains. Preserve explicit YAML and local reports.

### Verified Matter master control

- Add one guarded runtime service, `control_master_light`, bringing the catalog
  to 60 services while preserving the original 59 tools and their panel routes.
- Require an exact semantic-policy binding and execute/confirm; resolve the
  registered Matter node and endpoint internally before any device command.
- Check a fresh device read after restoring power, serialize pair commands,
  and prevent superseded work from issuing later actions. Never retry writes.
- Refresh only relevant attributes when color/brightness feedback disagrees,
  publishing a complete real snapshot through the HA Matter model. Verify on
  and off outcomes, including an explicit power-only-off warning on bulb failure.
- Allow bounded HA state publication after a fresh read before declaring an
  ON, color or brightness mismatch; retain true failures and supersession.
- Add opt-in `verified_matter` package generation. Existing helper-based master
  generation remains the default; unsupported feature platforms are blocked.

First public beta. Use a single Alexa Media Player account.

For migration instructions, see the repository-level `MIGRATION.md`.
The semantic model checks the shared Matter/Shelly package by default.
Include any additional sources explicitly in `package_paths`.

### Fixed

- Resolve voice diagnostics exclude native bridge implementation work, fixture
  rows and duplicate summaries. Theoretical commands are marked as simulations;
  discovery history has its own explanation and opens the matching report.
- Recalculate discovery outcome from saved reports without starting a discovery
  or presenting a historical failed attempt as a device incompatibility.
- Voice analysis uses explicit HA group membership, including saved group
  options when state attributes are absent, and distinguishes covered members
  from unavailable or unknown targets.
- Reject invalid provided selectors before inventory I/O or mutations, including
  requests with `allow_multiple`. Valid explicit selectors keep their identity.
- Preserve old room memberships until the intended target membership is freshly
  observed. Failed or uncertain adds and inventory failures block dependent
  removals; reports use sanitized exception types.
- Remove nine automatic ignore-policy form overrides; omitted policy paths use
  the integration's configured data directory.
- The panel refreshes the complete analysis and checks operation results instead
  of presenting HTTP completion alone as success.

### Changed

- The overview guides one device/problem at a time with effects, prerequisites,
  dated functional evidence and preview before confirmation. Advanced service
  tools stay in their dedicated view; report totals are not device-failure totals.
- See `docs/USO_QUOTIDIANO_IT.md` for the updated workflow and verification limits.

### Previously fixed

- Default ignore and semantic policy paths follow the integration's configured
  data directory, independently of per-service report-directory overrides.
  Explicit policy paths, configuration-directory containment and confirmation
  gates are preserved; new installations still use `alexa_surface_manager`.
