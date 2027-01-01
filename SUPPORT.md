# Support

Support is best-effort, with no guaranteed response time. Include the
installed ASM version and whether you used Marketplace or the manual ZIP.

## Installing or upgrading to 0.2.0

The [0.2.0 candidate](README.md#installing-020) is awaiting publication.
After publication, turn **Pre-releases included** off and check for `0.2.0`
in Marketplace. After restarting HA, verify the loaded version and
keep the existing ASM entry. Include your previous version in reports.

- If **0.2.0-beta.1** was linked, [check the session and inventory](README.md#first-check)
  before signing in again. Confirm the household from a fresh read.
  Renew only if prompted, with the same Amazon site and account.
- After an upgrade from **0.1.0**, ASM starts in local mode. To link Amazon, open
  **Alexa Surface Manager → Reconfigure** and follow the
  [sign-in steps](docs/INSTALLATION_CONTRACT.md#2-installation).

### Amazon access

Alexa Media Player (AMP) is optional. If both are installed, include
the AMP version and the value of `integration.alexapy_loaded_version`
from ASM diagnostics after a session check. A blank value before the
first Amazon request can be normal. AMP 5.24.1 should
load `1.40.0` and AMP 5.27.2 should load `1.41.0`. If the value differs
after an upgrade, restart Home Assistant and check again. Leave package
installation to Home Assistant. Never attach a sign-in URL or an Amazon
return URL.

In local mode, a cloud action such as an inventory refresh or an Alexa YAML
audit requires an Amazon connection. Link Amazon in ASM before retrying.
The local tools and saved reports are still available.

Run the [session and inventory checks](README.md#first-check) after linking.
For missing policies, manual YAML edits or unconfirmed light commands,
see [migration from 0.1.0](MIGRATION.md#upgrading-from-010). If a light
command times out, check the device before retrying.

### Removing or replacing a sign-in

Reloading ASM keeps the current sign-in. Removing the integration requests
revocation and leaves local reports in place. If Home Assistant warns about
an unused registration after removal or reconfiguration, check the devices
registered with Amazon. Keep the current ASM and AMP registrations. If you
cannot identify the old registration, avoid removing devices by guesswork.
Adding ASM again in local mode starts without a linked account.

## Published releases and earlier test scope

The [Marketplace checks](docs/AI_HANDOFF.md#phase-26r--marketplace)
covered [0.2.0-beta.1](README.md#beta-installation). Marketplace tests
of the stable 0.2.0 package are pending. Published **0.1.0** requires AMP.
The following observations predate the 0.2.0 beta.

The manual installation and a representative set of access checks passed
on Home Assistant OS 18.4 with Core 2026.12.2 and AMP 5.24.1. The checks
covered administrator, standard and anonymous requests to panel endpoints,
direct HA service access and rejection of missing queue previews.
The [service matrix](docs/MATRICE_SERVIZI_14A_IT.md#fase-14h) lists
local writes, verified recovery and all four live queue operations.
The first live queue test renamed an empty group on Alexa. ASM created and
deleted the group through separate services. The test used a manually supplied
proposal. The new form was tested through preview on an authenticated
instance and through execution with a synthetic catalog. If the name is
taken, choose another name. If the selection changed, refresh the group
list before preparing a new proposal.

The [device editor](docs/VERIFICA_PANNELLO_IT.md#fase-14g) generated
proposals for a virtual device on a live catalog. The test covered renaming,
adding, moving, removing from a room and restoring the original name.
The editor loads larger lists in pages of 250 from a single inventory.
If loading fails or another refresh replaces a page, use **Aggiorna elenco**
and check the selection again. **Solo nomi duplicati** counts devices with
shared names or aliases. If a choice is disabled, give the device a distinct
name in the Alexa app and refresh. See the [search guide](docs/VERIFICA_PANNELLO_IT.md#fase-14h).
If the destination cannot be
confirmed, keep the original membership. Refresh the inventory and inspect
both rooms before preparing any further changes. See the
[validation notes](docs/AI_HANDOFF.md) for the limits of these tests.

Review every proposed cloud or configuration change first. Follow the
individual action's `execute` and, where required, `confirm` settings.

If a request returns HTTP 400 for `expected_source_hash`, review the
current report and compare its SHA-256 with the value you sent. For room
sync, a nonempty `ignore_path` is rejected because this operation does
not apply exclusions. Review all proposed memberships before proceeding.

Private Amazon group discovery can fail. Check the latest inventory before
assuming that a requested change succeeded. Amazon can change the private
interfaces at any time.

## Outside the test scope

- Multiple Amazon accounts, untested Amazon regions or creating a new Amazon account.
- Provisioning a Smart Home skill or configuring AWS.
- Partial installations, modified forks and installations still using a
  legacy domain. See the [migration guide](MIGRATION.md).
- Unattended changes or public exposure of Home Assistant and the ASM panel.

## Getting help

1. Read the [installation contract](docs/INSTALLATION_CONTRACT.md) for
   failure modes and recovery steps.
2. For ordinary bugs, search existing issues when the tracker is available.
   Use the issue template for a new report. Include Home Assistant and ASM
   versions, AMP version if installed, steps with synthetic data, the expected result and the
   actual result.
3. Review the [redaction checklist](SECURITY.md#redaction-checklist).
   Never attach raw reports, credentials or Alexa payloads.

Report security problems [privately](SECURITY.md#reporting-a-vulnerability).
