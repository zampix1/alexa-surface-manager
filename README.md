# Alexa Surface Manager

Find out why an Echo might control the wrong light. Alexa Surface Manager
(ASM) shows a device's Alexa names, type and groups alongside its Home
Assistant entity and area. You can simulate a room command, review a
correction and read back the result.

ASM began on **4 July 2026**. The first public beta followed on **15 December 2026**.

**[Italian quick start](docs/USO_QUOTIDIANO_IT.md)** · [Illustrated manual (PDF)](docs/pdf/Manuale_Utente_Alexa_Surface_Manager_IT.pdf) · [Service reference (PDF)](docs/pdf/Riferimento_Servizi_Alexa_Surface_Manager_IT.pdf) · [Project history](HISTORY.md)

**[0.2.0 stable](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.2.0)** · [Install or upgrade](#installing-020)

This page describes 0.2.0 unless a version is specified. Panel labels are
in Italian. **Upgrading from 0.1.0?** Keep the existing entry and follow
the [migration checklist](MIGRATION.md#upgrading-from-010) before restarting.

| Version | Amazon access | Start here |
| --- | --- | --- |
| 0.2.0 stable | Sign in through ASM or stay local. Alexa Media Player (AMP) is optional. You edit HA configuration files yourself. | [Release notes](docs/RELEASE_NOTES_0.2.0.md) · [Installation](#installing-020) |
| [0.2.0-beta.1, public pre-release](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.2.0-beta.1) | Uses its own Amazon registration. | [Beta installation](#beta-installation) · [Upgrade from beta](MIGRATION.md#upgrading-from-020-beta1) |
| [0.1.0, published release](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.1.0) | Requires AMP. This version can edit user YAML. | [Marketplace](#marketplace-hacs) · [Manual ZIP](#published-010-zip) · [Upgrade from 0.1.0](MIGRATION.md#upgrading-from-010) |

## First visit

Open **Alexa Surface Manager** from the Home Assistant sidebar as an
administrator. In **Casa**, read the catalog and start with one room.
Opening the panel uses local reports. Reading Alexa saves reports in HA
and leaves the catalog unchanged.

![Casa ready for the first catalog read](docs/screenshots/first-use.png)

| What happened? | Where to look |
| --- | --- |
| Alexa asks which light you mean | **Dispositivi → Nomi o alias in comune**. Compare the room, name and aliases before renaming a device. |
| A room command affects the wrong devices | **Stanze → Simula**. Check the Echo, the potential targets and any excluded devices. |
| A device appears in Alexa but is missing in HA | **Dispositivi → Collegamento a Home Assistant**. Check which HA installation published it. |
| A bulb and its power relay both appear | **Dispositivi → Abbina relè e lampadina**. Review the configuration for a single voice target. |
| A request timed out | **Attività → Risultati della coda**. Read back the result before retrying. |
| You know a service name | Search **Strumenti** by task, command or service name. Opening a shortcut does not execute it. |

**Vista classica** opens the earlier layout. **Vista guidata** returns to
the five destinations. The browser remembers an explicit choice when local
storage is available.

## Installation

### Before installing

Back up Home Assistant, its configuration, ASM reports and policies.
Use one installation method per instance. An isolated HA installation
can still change the real Alexa account once linked. Start with read-only
checks. A local restore cannot undo changes in Amazon's cloud.

Use an active HA administrator account. The sidebar supplies the current
HA session to ASM. Keep reports outside `www` and treat backups and login
links as private. Read the [security policy](SECURITY.md) before sharing
logs or screenshots.

### Installing 0.2.0

If upgrading, keep the existing ASM entry and
review the [migration guide](MIGRATION.md) before replacing any files.

- In **[Marketplace](docs/INSTALLATION_CONTRACT.md#marketplace)**, add the
  repository by link for a new installation while the
  [default catalog submission](https://github.com/hacs/default/pull/16458)
  is under review. Turn **Pre-releases included** off.
  Select `0.2.0` for a new installation. For an upgrade, open **Settings →
  Updates** and proceed only if the target is `0.2.0`.
- For a **manual installation**, download the [0.2.0 installation ZIP](https://github.com/zampix1/alexa-surface-manager/releases/download/0.2.0/alexa_surface_manager-0.2.0.zip)
  and [SHA256SUMS.txt](https://github.com/zampix1/alexa-surface-manager/releases/download/0.2.0/SHA256SUMS.txt).
  Verify the ZIP's SHA-256 against its entry. Extract and copy the entire
  `custom_components/alexa_surface_manager/` folder into
  `<config>/custom_components/`, replacing the previous component folder.

Restart Home Assistant and check the loaded version. Marketplace can show
0.2.0 while Core is still running the previous version. The
[Marketplace checks](docs/AI_HANDOFF.md#phase-26u--stable-marketplace)
covered a clean installation and both upgrade paths below, using the
custom repository with pre-releases disabled.

| Starting point | Next step |
| --- | --- |
| New installation | Open **Settings → Devices & services → Add integration → Alexa Surface Manager**. Choose **Local only** or select your Amazon site. |
| 0.2.0-beta.1 | If linked, [check the session and read a fresh catalog](#first-check) to verify the household. Renew only if prompted, with the same Amazon site and account. You can keep using local mode. |
| 0.1.0 | The existing entry starts in local mode. [Review your policies](MIGRATION.md#reports-and-policies). To use Alexa, choose **Reconfigure** on that entry and link Amazon through ASM. |

### Linking Amazon

Open the link in ASM. Enter passwords and verification codes only on Amazon.
If the **start** of the final address exactly matches the return prefix
displayed by ASM, paste the full address into ASM's masked field within
ten minutes. A blank page or “Page Not Found” can still be the final page.
An `/ap/register` page is an intermediate step. Keep all sign-in and return
URLs private. Open the sidebar and run the [first check](#first-check).

For an Italian Alexa account the sign-in page can use `www.amazon.com`
while the catalog stays on `amazon.it`. See the [installation contract](docs/INSTALLATION_CONTRACT.md#2-installation)
for the full flow. ASM supports one linked account. Inventory and room
analysis require no Smart Home skill or `alexa.yaml`.

<details>
<summary>What local mode looks like</summary>

![Casa with local reports available and Amazon still to be linked](docs/screenshots/local-mode.png)

A fresh installation has no saved inventory. To read Alexa, choose
**Reconfigure** on the ASM integration entry. **Configure** edits the
report directory and room mappings.

</details>

### Beta installation

For **0.2.0-beta.1** on a separate HA instance, enable **Pre-releases
included** and select `0.2.0-beta.1` explicitly. The [Marketplace tests](docs/AI_HANDOFF.md#phase-26r--marketplace)
covered this beta and the upgrade from 0.1.0. With no version specified,
a fresh install fetched 0.1.0.

For manual installation, verify the [beta ZIP](https://github.com/zampix1/alexa-surface-manager/releases/download/0.2.0-beta.1/alexa_surface_manager-0.2.0-beta.1.zip)
against [SHA256SUMS.txt](https://github.com/zampix1/alexa-surface-manager/releases/download/0.2.0-beta.1/SHA256SUMS.txt).
Follow the [tagged instructions](https://github.com/zampix1/alexa-surface-manager/blob/0.2.0-beta.1/README.md#beta-installation)
and [beta release notes](docs/RELEASE_NOTES_0.2.0-beta.1.md).

### Marketplace (HACS)

These steps apply only to **0.1.0**. Set up and sign in to AMP first.
The [installation tests](docs/MATRICE_SERVIZI_14A_IT.md#fase-25d) used
the custom repository on Core 2026.12.2.

1. In **Settings → Marketplace → Add from link**, paste
   `https://github.com/zampix1/alexa-surface-manager`. Connect GitHub if
   prompted and choose **Integration** if asked.
2. Open **Alexa Surface Manager**. Leave **Pre-releases included** off
   and select `0.1.0`. If another version or commit ID is shown,
   use **Install another version** to select the `0.1.0` tag.
3. Install and restart Home Assistant. For a new installation, add ASM
   under **Devices & services**. On upgrade, keep the existing entry.
   Follow the [0.1.0 instructions](https://github.com/zampix1/alexa-surface-manager/blob/0.1.0/README.md#installation).

### Published 0.1.0 ZIP

For manual installation, download the [0.1.0 ZIP](https://github.com/zampix1/alexa-surface-manager/releases/download/0.1.0/alexa_surface_manager-0.1.0.zip)
and [SHA256SUMS.txt](https://github.com/zampix1/alexa-surface-manager/releases/download/0.1.0/SHA256SUMS.txt).
Compare the ZIP's SHA-256 with its entry in that file. Follow the
[tagged installation guide](https://github.com/zampix1/alexa-surface-manager/blob/0.1.0/README.md#installation).
This release requires AMP.

## First check

1. In **Casa**, select **Leggi dispositivi e stanze** or **Aggiorna elenco**.
   ASM checks the session when needed. Confirm you recognize the household
   and that the read completed before interpreting a missing device.
2. Choose **Confronta con Home Assistant** to compare group membership
   with HA areas. An audit counts memberships. One device can belong to
   multiple groups or to none.
3. In **Dispositivi**, search by name, alias, room, type, manufacturer or
   entity ID. Open a card and compare the two names, device types, HA area
   and Alexa groups. **Torna ai risultati** restores your filters.
4. In **Stanze**, select a room and a command, then **Simula**. ASM
   estimates possible targets from the inventory. It sends no device command.
   Only an observed voice command can show how Alexa interpreted a phrase.

<details>
<summary>Read the device filter, card and room simulation</summary>

| Filter | Meaning on the current HA installation |
| --- | --- |
| Entità trovata | HA returns an entity state. |
| Entità non disponibile | HA reports the entity as unavailable or has a registry entry without a current state. |
| Entità non trovata | Alexa has an HA reference missing from both states and registry. Check the publishing instance. |
| Collegamento da verificare | ASM has a reference but cannot verify it reliably. |
| Nessun riferimento HA | ASM cannot identify an HA reference for the device. |

![A catalog reference missing from the current HA instance](docs/screenshots/device-filter.png)

![Reading lamp with Alexa and HA names, area and group](docs/screenshots/device-card.png)

![Simulating a lighting command in Studio](docs/screenshots/room-simulation.png)

</details>

For a direct check in **Developer tools → Actions**, run
`alexa_surface_manager.check_alexa_session` followed by
`alexa_surface_manager.refresh_inventory`. Both query Alexa and save local
reports. The broader **Aggiorna analisi** workflow also checks optional
features when their prerequisites are available.

## Moving a light between Alexa rooms

Suppose you moved a reading lamp from the study (*Studio*) to the library
(*Biblioteca*). The example screens use synthetic household data.

1. Choose **Dispositivi → Lampada da lettura → Modifica nome o stanza su Alexa**.
   Select **Sposta in un’altra stanza** and check the source and destination.
2. Choose **Prepara spostamento → Verifica anteprima**. Check the two steps,
   the lamp and the deadline. The HA area stays unchanged.
3. To proceed, type `EXECUTE` and choose **Apri riepilogo finale**. You
   can still cancel. **Conferma spostamento** starts the change. ASM checks
   the destination before removing the source membership.
4. Check **Attività → Risultati della coda**. For an uncertain result,
   use **Rileggi le stanze** when offered. If the target membership is
   present and the old one is gone, stop there.

<details>
<summary>Follow the move from draft to verified result</summary>

![Moving the reading lamp from Studio to Biblioteca](docs/screenshots/room-move.png)

![Reviewing both steps before confirming the move](docs/screenshots/room-review.png)

![Activity for the example move](docs/screenshots/activity.png)

</details>

**Rivedi la coda** returns to a pending proposal. A preview lasts up to
five minutes and expires earlier if the plan reaches 24 hours. Reloading
requires a new preview. Removing a device from a room keeps it in Alexa.
To reverse a successful move, review a separate move in the other direction.

For a room name, open **Stanze → Rinomina un gruppo Alexa**. After a restart
use **Aggiorna gruppi**. Review the target and both names before confirming.
For an uncertain rename or a single membership change, use **Ricontrolla il
dispositivo** when offered. After a reload, refresh the inventory in **Casa**
before preparing a new change.

## Reviewing changes

| Task | What can change |
| --- | --- |
| Rename or edit room membership in the queue | The selected Alexa name or membership, after preview and final confirmation. |
| Compare HA exposure | ASM shows the lines to edit in your YAML. Apply them manually, validate HA, use your existing discovery process and refresh the catalog. |
| Save ASM rules | Dedicated services can write the two fixed policy files after review and explicit authorization. |
| Apply HA area suggestions | The selected HA assignments can change. Preview `rollback_apply_report` against the execution report to review eligible reversals. |
| Run a direct service | Check that service's fields. Direct rename and membership changes take `execute`. Deletions require both `execute` and `confirm`. |

Review the exact targets and source report. If the source or its digest
changes, regenerate the proposal. Restore a policy from its recorded
backup only after comparing the files. Report pruning and cloud deletions
have no automatic rollback. See the [service reference](docs/RIFERIMENTO_SERVIZI_IT.md).

## Composite lights

**Dispositivi → Abbina relè e lampadina** prepares configuration for a
single HA light. Review the package, exposure and semantic policy snippets
before installing them manually. Select brightness and white temperature
for a tunable-white bulb. Expose the combined light and check whether
the relay or bulb also appears under another name.

<details>
<summary>See the wizard, power status and command search</summary>

![Relay and smart bulb with supported functions](docs/screenshots/composite-wizard.png)

**Stato delle luci composte → Aggiorna stato** reads HA without operating
the light. When power is cut, the last bulb report is historical. Check
for fresh feedback after power returns.

![Relay off with the previous bulb report shown separately](docs/screenshots/light-status.png)

![Finding a command by task in Strumenti](docs/screenshots/tool-index.png)

</details>

## Monitoring

Each diagnostic entity reads its own report. An unavailable value can mean
that the report has never run. Check HA for the actual entity IDs. Typical
ones include `sensor.alexa_surface_manager_session_status`,
`sensor.alexa_surface_manager_voice_status`,
`sensor.alexa_surface_manager_voice_critical` and
`sensor.alexa_surface_manager_attention_status`.

## Known limits

- ASM uses unofficial Amazon interfaces. Availability can vary by account
  and region. Amazon can change these interfaces. Review the terms for
  your account. The minimum HA version is unverified.
- Publishing HA entities requires a separate Smart Home connection.
  Discovery can fail. ASM 0.2.0 removes targeted adoption through HA.
  Native bridge previews are simulations.
- A state report can arrive before a bulb responds physically. Check the
  light before retrying. Existing scripts and templates stay in place.
- User-initiated service calls require an active administrator. Trusted HA
  automations can run with internal contexts. Users with access to
  diagnostic entities can see aggregate counts and status. Public exposure
  of HA or the ASM panel is unsupported.

## Settings and removal

Use **Configure → Advanced** for the private report folder and room
mappings. Edit the rows or the JSON representation of `room_name_map`
one at a time. Saving reloads ASM and invalidates pending previews.

Removing a linked entry requests deregistration from Amazon. Check the
account if cleanup fails. An explicit legacy YAML declaration can keep
local services active. For a full uninstall, remove that declaration,
remove the entry and component files, then restart HA. Reports and
policies remain on disk. Review them before removal.

## Documentation

- [Guida rapida in italiano](docs/USO_QUOTIDIANO_IT.md) · [Manuale illustrato](docs/MANUALE_UTENTE_IT.md)
- [Command index](docs/MATRICE_COMANDI_IT.md) · [Service checks](docs/MATRICE_SERVIZI_14A_IT.md) · [Panel checks](docs/VERIFICA_PANNELLO_IT.md#fase-26n--pannello-su-home-assistant-os)
- [Echo sensor research](docs/SENSORI_ECHO_IT.md) · [Installation contract](docs/INSTALLATION_CONTRACT.md)
- [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Security](SECURITY.md) · [Support](SUPPORT.md) · [Apache 2.0 license](LICENSE)
