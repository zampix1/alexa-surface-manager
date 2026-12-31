# Alexa Surface Manager

Alexa Surface Manager (ASM) lets a Home Assistant administrator compare
Alexa's device and room inventory with Home Assistant. Use it to investigate
duplicate device names, missing room assignments and differences between
what Home Assistant exposes and what Alexa has actually added.

[**0.1.0 release notes**](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.1.0) · [Installation](#installation) · [Guida in italiano](docs/USO_QUOTIDIANO_IT.md) · [Project history](HISTORY.md)

ASM began on **4 July 2026** as a way to check why an Echo might control
the wrong light. The first public beta followed on **15 December 2026**.

> **0.2.0-beta.1 · unreleased candidate.** This checkout changes Amazon sign-in,
> YAML editing and light control. The published **0.1.0** ZIP and Marketplace
> release still use Alexa Media Player (AMP) credentials and can edit user
> YAML. See the [0.1.0 instructions](https://github.com/zampix1/alexa-surface-manager/blob/0.1.0/README.md)
> for that release. The [migration checklist](MIGRATION.md#upgrading-from-010)
> covers the changes on this branch.

## First visit

After installing or updating, restart Home Assistant and check the
installed version. Start with **Casa → Leggi dispositivi e stanze** to
see what Alexa knows before making changes.

The panel opens in **Casa** with five destinations. Choose **Vista classica**
to use the original layout or **Vista guidata** to come back. ASM remembers
explicit choices in this browser when local storage is available. The
published beta.2 predates the guided layout.

If opening fails, follow the message about access or connectivity, then
choose **Riprova ad aprire il pannello**. This only reads saved reports.

Select **Leggi dispositivi e stanze**, then **Confronta con Home Assistant**
to compare room assignments. Both save reports without changing Alexa.
Search by name or entity ID to open a device. In **Stanze**, pick a room and
select **Simula** to see which lights or blinds could respond. The estimate
uses the saved catalog and sends no device command. **Dispositivi** compares
duplicate names and helps pair a power relay with a smart bulb. **Attività**
shows recent results and recovery options. **Strumenti** finds commands by
name, task or service code. Opening a tool shows its effect and prerequisites.
If a check has never run, the panel offers a starting point. A zero means
the corresponding count was actually reported.

If a move times out, use **Rileggi le stanze** when offered. **Stanze
ricontrollate** means the device was later found in the destination and
absent from the source. Leave that move alone and check any remaining
uncertain results separately.

See the [illustrated Italian manual](docs/pdf/Manuale_Utente_Alexa_Surface_Manager_IT.pdf),
the [daily walkthrough](docs/USO_QUOTIDIANO_IT.md#vista-guidata)
and the [latest panel checks](docs/VERIFICA_PANNELLO_IT.md#fase-24b).
The [first-use comparison](docs/VERIFICA_PANNELLO_IT.md#fase-21g)
lists the steps, the lab checks and what still needs human testing.

<details>
<summary>Explore the guided view with an example household</summary>

Read the catalog, open a device and check which lights might respond.

![First read from Casa](docs/screenshots/first-use.png)

![Reading lamp in the study, as seen by Alexa and Home Assistant](docs/screenshots/device-card.png)

![Room simulation with three possible lights and an excluded blind](docs/screenshots/room-simulation.png)

The light wizard prepares configuration snippets. For a specific task,
try searching for the words you would use with Alexa.

![Relay and bulb selection with reported features](docs/screenshots/composite-wizard.png)

![Switched supply off and the last bulb report](docs/screenshots/light-status.png)

![Command search for “spegni le luci”](docs/screenshots/tool-index.png)

</details>

## Moving a light between Alexa rooms

In this example, a lamp has moved from the study (*Studio*) to the library
(*Biblioteca*). The screenshots use synthetic data in the development
panel. Open **Lampada da lettura → Modifica nome o stanza su Alexa**,
choose **Sposta in un’altra stanza** and check both room names.

<details>
<summary>Follow this move from draft to verification</summary>

![Lampada da lettura with Studio as source and Biblioteca as destination](docs/screenshots/room-move.png)

Choose **Prepara spostamento**, then **Verifica anteprima**. Check the
two rooms and the expiry time. This leaves the Home Assistant area unchanged.

![Verified preview of one move with two steps](docs/screenshots/room-review.png)

Type `EXECUTE` exactly and choose **Apri riepilogo finale**.
You can still cancel. Only **Conferma spostamento** starts the move.
**Rivedi la coda** returns to a pending proposal after navigating away.
See the [review and cancellation checks](docs/VERIFICA_PANNELLO_IT.md#fase-21e).

In **Attività**, expand **Risultati della coda** to check where the lamp ended up.

![Activity showing the verified move from Studio to Biblioteca](docs/screenshots/activity.png)

</details>

We also tested the [guided view against Alexa](docs/VERIFICA_PANNELLO_IT.md#fase-21f)
using temporary virtual devices and groups. We reversed moves and renames
through new, independently reviewed changes. During a move ASM checks that
the device is in the destination before removing the old membership.
If the catalog is inconsistent, refresh it and inspect both rooms before
retrying. See the [recovery steps](docs/MANUALE_UTENTE_IT.md#tornare-alla-situazione-precedente).

If a reply is lost, check **Attività**. Use **Ricontrolla il dispositivo**
for an uncertain rename or single room edit, or **Rileggi le stanze** for a
move, when offered. Both read the inventory. If it already shows the
requested result, stop there. After a reload, refresh the list in **Casa**
and check the device before preparing another change.

## Getting started

**Upgrading from a beta?** Back up Home Assistant and keep your existing
installation method, configuration entry and light templates. Version
`0.1.0` uses the same integration code as beta.3. You can leave prereleases
disabled. In **Settings → Updates**, check that **Alexa Surface Manager**
offers `0.1.0`. After updating, restart Home Assistant and refresh the
inventory in **Casa**.

The published 0.1.0 ZIP and the built-in Marketplace were tested on a separate
Home Assistant OS 18.4 instance with Core 2026.12.2 and Alexa Media
Player 5.24.1. Those results cover the old sign-in path. On a test instance missing your real
Home Assistant entities, review
the inventory only. Reconciliation proposals could affect the shared account.

**Start with read-only analysis.** The queue keeps selection references
and a per-tab marker for interrupted submissions. Reloading clears previews.
Queue execution requires a fresh proposal and a matching preview. We created
an empty Alexa group, renamed it through the queue from a manually prepared
proposal and deleted it through ASM. Two fresh inventories matched the
original catalog. On a temporary virtual device we also verified the other
three [queue operations on Alexa](docs/MATRICE_SERVIZI_14A_IT.md#fase-14f).
ASM renamed it, added it to one room, moved it to another and removed it
from that room. We restored the name and removed all test objects.
Those tests predate the sign-in and YAML changes on this branch.

**Manage a device.** In **Dispositivi**, open its card and choose
**Modifica nome o stanza su Alexa**. The classic path is
**Risolvi → Gestisci un dispositivo Alexa**.
Refresh the list, search by device or room, then choose rename, add, move
or remove. The prepare button opens a review of just that change.
Check the names and both rooms before confirming. A move adds the destination
and verifies membership before dropping the source. Removing from a room
keeps the device on Alexa. Home Assistant areas and entity IDs stay unchanged.
Search across the entire inventory by name, alias, room, manufacturer or
HA entity ID. Results appear 50 at a time. **Nomi o alias in comune**
in the guided list or **Solo nomi duplicati** in the editor shows
devices that share a name or alias. Check the entity and room, then rename
one device at a time. Ambiguous choices are disabled. See the
[device walkthrough](docs/VERIFICA_PANNELLO_IT.md#fase-14h).

**Rename an Alexa group.** Choose **Stanze → Rinomina un gruppo Alexa**.
After a restart or account switch, choose **Aggiorna gruppi** first.
Select the group, enter the new name and choose **Prepara la rinomina**.
Review both names and run the preview before confirming. The panel
checks the group identity again after execution. If verification fails,
refresh the inventory before retrying. The [panel walkthrough](docs/VERIFICA_PANNELLO_IT.md#fase-14e)
covers this flow and its test scope.

**Upgrading direct service calls.** Regenerate the source reports and review
the selection before applying changes. `build_approved_policy_plan` requires
one or more entries suggested by the policy editor. `build_approved_yaml_plan`
requires each selected service and its full data to match a single proposal.
Both reject empty or mismatched selections. On this branch,
`apply_alexa_yaml_plan` produces a diff for manual editing. Leave
`execute` off. Back up your file, apply the reviewed lines yourself and
validate the Home Assistant configuration. Check exposure again after
restarting. The [service matrix](docs/MATRICE_SERVIZI_14A_IT.md) records
the release tested in each trial.

**Recovery.** Save the reviewed report and its SHA-256. A mismatch on
`apply_alexa_yaml_plan`, `apply_policy` or `apply_repair_plan` returns HTTP
400. Review the current source before retrying. The hash identifies the
report. Check the target file separately. For ASM policy files with a
backup, restore the exact file in `backup_path` manually. For an entity assigned
by `apply_ha_area_suggestions`, preview `rollback_apply_report` on the
successful execution report. A stale assignment is skipped.

## Before installing

- **Amazon access.** The development build has its own Amazon sign-in.
  Alexa Media Player (AMP) is optional. The candidate accepts
  `alexapy>=1.40.0,<1.43.0`, including the versions used by AMP 5.24.1
  and 5.27.2. See [upgrading with AMP](MIGRATION.md#upgrading-from-010).
  Private Amazon interfaces may change without warning.
  Review the terms applicable to your account before testing.
- **Access control.** Data, actions and user-initiated services require an
  active administrator. Open ASM from the **Home Assistant sidebar**.
  The panel sends requests through Home Assistant without reading browser
  credentials. The public HTML and JavaScript contain no installation data.
  Choose a private report folder outside `www`. If you used that folder
  before, [review existing reports](MIGRATION.md#upgrading-from-010).
  Trusted internal HA contexts can still run automations. Users with access
  to diagnostic entities can see their counts and status. Detailed report
  attributes and file paths are excluded from those states. See the
  [installation contract](docs/INSTALLATION_CONTRACT.md#6-lifecycle-contract).
  Public exposure of Home Assistant or the panel is unsupported.
- **Backups.** Back up Home Assistant before installation and before changing
  configuration. Preserve policy files and reports separately. Restoring a
  local backup cannot undo changes to the Alexa account, including discovery,
  device deletion or changes to group membership.
- **Privacy.** Reports contain sensitive device names, rooms, identifiers and
  account metadata. Keep reports local. Read the [redaction guidance](SECURITY.md)
  before sharing any logs, screenshots or diagnostics.

## Installation

### Development build

Use an isolated Home Assistant instance and an administrator account.
This branch has no published installer. The
[installation contract](docs/INSTALLATION_CONTRACT.md#2-installation)
explains how to test the code in this checkout.

1. Back up Home Assistant. For a fresh test, copy the complete
   `custom_components/alexa_surface_manager/` directory from this checkout
   to `<config>/custom_components/`. Restart Home Assistant.
2. Open **Settings → Devices & services → Add integration → Alexa Surface
   Manager**. If the entry already exists, keep it and choose **Reconfigure**.
3. At first setup choose **Local only** for saved reports or your Amazon site
   to link one account. Follow the link and complete sign-in on Amazon.
   If the address starts with the exact return prefix shown in ASM, copy
   it even if Amazon displays “Page Not Found”. Paste the full URL only
   into the ASM form. Keep it out of chats, screenshots and issues.
4. Open **Alexa Surface Manager** from the sidebar. After linking, run the
   [first check](#first-check) before preparing changes.

A Smart Home skill, `alexa.yaml` and policy files are optional for inventory
and room analysis. The minimum Home Assistant version is unverified.
See [migration](MIGRATION.md) before updating an existing installation.

### Published 0.1.0 ZIP

This release requires Alexa Media Player. The procedure above for linking
Amazon directly in ASM applies only to the development build.
Download the [installation ZIP](https://github.com/zampix1/alexa-surface-manager/releases/download/0.1.0/alexa_surface_manager-0.1.0.zip)
and [SHA256SUMS.txt](https://github.com/zampix1/alexa-surface-manager/releases/download/0.1.0/SHA256SUMS.txt).
Compare the ZIP's SHA-256 with its entry in that file and follow the
[tagged installation guide](https://github.com/zampix1/alexa-surface-manager/blob/0.1.0/README.md#installation).

### Marketplace (HACS)

Starting with Home Assistant 2026.11, [HACS is the built-in Marketplace](https://www.hacs.xyz/docs/marketplace/).
These steps install **published 0.1.0**. Keep one installation method.

1. Back up Home Assistant and install Alexa Media Player as described above.
2. In **Settings → Marketplace → Add from link**, paste
   `https://github.com/zampix1/alexa-surface-manager`.
   [Connect GitHub](https://www.home-assistant.io/integrations/marketplace/#connecting-github)
   when prompted. Select **Integration** if asked.
3. Open **Alexa Surface Manager**. Leave **Pre-releases included** off
   and check that the proposed version is `0.1.0`. If a short commit ID
   appears, open **Install another version** and check for the release tag.
   If missing, refresh the repository information and check Releases.
4. Install and restart Home Assistant. On first installation
   add ASM under **Devices & services**. On upgrade keep the existing entry.
   Choose **Settings → Updates** for subsequent updates.

**After an update** keep your current entry and light templates.
Restart Home Assistant even if the update disappears from the list as
soon as the download finishes. Reopen ASM and refresh the inventory in
**Casa**. Choose **Vista guidata** if the panel opens in classic mode.

With prereleases disabled, the built-in Marketplace selected `0.1.0`
for both a [clean install and an upgrade from beta.3](docs/MATRICE_SERVIZI_14A_IT.md#fase-25d)
on Core 2026.12.2. Both tests used the custom repository. All 54 files
matched the published ZIP. Home Assistant loaded `0.1.0` after restart.
The [earlier beta.2 upgrade](docs/MATRICE_SERVIZI_14A_IT.md#fase-24f)
used the prerelease channel.
For version checks and rollback, see the
[installation contract](docs/INSTALLATION_CONTRACT.md#marketplace).
The standalone HACS integration on earlier Core versions remains untested.

## First check

Open **Casa** or **Panoramica** in classic view. Opening the
panel uses local reports. The following actions read Alexa and save new
reports locally.

1. Choose **Leggi dispositivi e stanze**. ASM checks the session when
   needed and reads the Alexa catalogue. On the development build, use
   **Reconfigure** in ASM if Amazon sign-in is required.
2. Select **Confronta con Home Assistant** to compare group membership
   with Home Assistant areas. Publishing new entities requires a separate
   Smart Home connection. The comparison leaves both systems unchanged.
3. Search all devices by name, alias, entity ID, type, manufacturer or room.
   **Solo da esaminare** narrows the list to devices that need review.
   Open a result to compare the names, types, areas and Alexa groups.
   **Torna ai risultati** restores the filters and position in the list.
4. Choose **Modifica nome o stanza su Alexa** to open the existing editor.
   Verify the exact target in the queue before confirming any changes.

For a broader review, **Aggiorna analisi · 35 passaggi** remains available.
See the [daily guide in Italian](docs/USO_QUOTIDIANO_IT.md#al-primo-avvio).

For a narrower check, use the two actions below.

In **Developer tools → Actions**, run these actions in order with the default
settings. Both query Alexa and write local reports without changing Alexa.

1. `alexa_surface_manager.check_alexa_session` checks the session.
   If authorization fails, restore access before continuing.
2. `alexa_surface_manager.refresh_inventory` reads endpoints, groups and
   memberships. Check for query errors or incomplete results before
   interpreting a missing device as a configuration problem.

Start with one room. Compare its Echo, lights and covers with the devices
listed in Home Assistant. A matching inventory shows how devices are grouped.
Only an observed command can establish how Alexa interpreted a spoken request.

## What you can investigate

| Question | Where to start |
| --- | --- |
| Why does Alexa ask which device I mean? | Review duplicate names, voice targets and rename suggestions. |
| Is the device in the correct room? | Compare Home Assistant areas with Alexa groups and review proposed membership changes. |
| Did a device appear after discovery? | Refresh the inventory and compare snapshots. |
| Which entities does my skill expose? | Audit an existing AASKA/HAASKA-style `alexa.yaml` and preview the proposed edits. |
| Which findings should I ignore or group together? | Preview the ignore and semantic-device policies before writing files. |
| What would a native bridge send? | Inspect discovery and directive previews without dispatching commands. |

## Reviewing changes

1. Run a dry run with `execute: false` where available. Review the exact
   targets, changes and backup options. Stop if a target is ambiguous.
2. For approved changes, follow the selected action's schema. Direct renames
   and membership changes take `execute: true`. Deletions also require
   `confirm: true`. For a panel rename or a room membership edit, run
   the preview and review each action. Type `EXECUTE` and confirm
   the final list before the deadline. The preview lasts up to five minutes
   and can expire sooner if the plan reaches 24 hours. A reload requires
   new previews.
3. Read back the affected state. If the result is uncertain, check a fresh
   inventory before taking any further action. Avoid automatic retries.
   Recovery varies by action. Some file edits provide a local `.bak`,
   while cloud deletions and report pruning have no automatic rollback.

## Known limits

- **Discovery.** Group discovery through the private Amazon API can fail.
  This branch removes targeted adoption through HA's Alexa integration.
  After editing exposure, use your existing discovery process and refresh
  ASM's inventory to check what actually appeared.
- **Room plans.** Ambiguous area names, retired devices and missing room
  assignments can affect suggestions. Check each target before applying
  changes. Avoid unattended bulk changes.
- **Account selection.** Use one account. After linking, check that the
  listed devices belong to the intended household before making changes.
- **YAML edits.** ASM shows proposed changes to your Home Assistant files.
  You decide which lines to add or remove. The only writable policies are
  `ignore.yaml` and `semantic_devices.yaml` under `<config>/alexa_surface_manager/`.
  Changing the reports folder leaves these paths fixed.
- **Composite lights.** Select **Dispositivi → Abbina relè e lampadina**
  to pair a relay with a smart bulb. Review the three YAML
  fragments before installing them manually. You can use existing scripts
  or ASM with a registered bulb. All ASM controllers, including previous
  Matter bindings, wait for Home Assistant state reports. For tunable
  white only, select brightness and white temperature explicitly.
  New ASM templates adapt white presets to the
  bulb's reported Kelvin range. To update an existing light, follow the
  [temperature guide](docs/USO_QUOTIDIANO_IT.md#quando-il-bianco-richiesto-supera-i-limiti-della-lampadina).
  The [virtual light checks](docs/MATRICE_SERVIZI_14A_IT.md#fase-23e)
  cover power recovery, brightness, white temperature and color. An
  integration can report a change before the lamp responds physically.
  See the [Italian setup guide](docs/USO_QUOTIDIANO_IT.md#verifica-tramite-home-assistant).
- **Reading a switched light.** Open **Dispositivi → Stato
  delle luci composte** and select **Aggiorna stato**. If the relay is off,
  a previous “on” reading appears only as history. After power returns,
  check the time of the next HA report. Refreshing reads local HA states
  without sending commands. See the [status guide](docs/USO_QUOTIDIANO_IT.md#come-leggere-lo-stato-di-una-luce-composta).
- **Compatibility.** Untested regions, new Amazon account onboarding and
  custom skill provisioning are outside the supported scope. See the
  [current validation notes](docs/AI_HANDOFF.md) and [support scope](SUPPORT.md).

## Settings and removal

Use **Reconfigure** to link Amazon. In **Configure → Advanced** choose the report
directory (default `alexa_surface_manager` under `<config>`) and map HA areas to
Alexa rooms. The rows and the optional JSON field edit the same
`room_name_map`. Use one representation at a time.

Saving changes automatically reloads the entry. Review proposals again
after a reload. Each diagnostic sensor becomes available when its own
report supplies a valid value. A session check works before the first
repair plan.

Removing or disabling the last active configuration immediately removes
the sidebar and services. The retained routes return HTTP 404 to an
administrator until setup runs again. Explicit legacy YAML can keep ASM
active. Remove the YAML declaration as well for a full uninstall.

Remove the integration under **Settings → Devices & services**, remove
`<config>/custom_components/alexa_surface_manager/` and restart Home Assistant.
Reports and policies remain on disk. Review them before manual cleanup.
Removing a linked entry attempts to revoke ASM's Amazon registration.
If that fails, check your Amazon account. Alexa's inventory and your
`alexa.yaml` remain in place.

## Documentation

The Italian guides and PDFs cover the development candidate. Screenshots
still illustrate the 0.1.0 panel. See the [published guides](https://github.com/zampix1/alexa-surface-manager/tree/0.1.0/docs)
for the current release.
The catalog has 61 cards for 59 distinct services. Some
services have more than one preset. The remaining service is the internal
controller used by light templates.

- [Guida rapida in italiano](docs/USO_QUOTIDIANO_IT.md)
- [Manuale utente](docs/MANUALE_UTENTE_IT.md) · [PDF](docs/pdf/Manuale_Utente_Alexa_Surface_Manager_IT.pdf)
- [Riferimento servizi](docs/RIFERIMENTO_SERVIZI_IT.md) · [PDF](docs/pdf/Riferimento_Servizi_Alexa_Surface_Manager_IT.pdf)
- [Collaudo dei 60 servizi su Home Assistant](docs/MATRICE_SERVIZI_14A_IT.md)
- [Sensori Echo · risultati e limiti delle prove](docs/SENSORI_ECHO_IT.md) (research only)
- [Contributing and local checks](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)
- [Security](SECURITY.md) · [Support](SUPPORT.md) · [Apache 2.0 license](LICENSE)
