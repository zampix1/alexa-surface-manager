# Alexa Surface Manager 0.2.0-beta.1

**Public pre-release · 1 January 2027.** You can now use ASM without
Alexa Media Player. [0.1.0](https://github.com/zampix1/alexa-surface-manager/releases/tag/0.1.0)
remains the stable release.

**Upgrading from 0.1.0?** Back up Home Assistant and keep your integration
entry. The beta starts in local mode. Open **Reconfigure** to reconnect
Amazon, then review any automations that expect ASM to write YAML.
Read the [upgrade checklist](../MIGRATION.md#upgrading-from-010) before installing.

## Install the beta

Download the [installation ZIP](https://github.com/zampix1/alexa-surface-manager/releases/download/0.2.0-beta.1/alexa_surface_manager-0.2.0-beta.1.zip)
and [SHA256SUMS.txt](https://github.com/zampix1/alexa-surface-manager/releases/download/0.2.0-beta.1/SHA256SUMS.txt).
Verify the ZIP, then follow the [installation steps](../README.md#beta-installation).
The automatically generated source archives include the entire repository.

ZIP SHA-256 `78bf50f234a6bde3aa664612b6dc6d1777b65dac7054c5b19b5ecb217149ead4`

## What changes for you

**Link Amazon directly in ASM.** Sign in using the same Amazon site and
account as Alexa. You can also stay local and read saved reports. ASM has
its own registration, stores its own refresh token and keeps session
cookies in memory. Alexa Media Player (AMP) is optional.

**Check which installation knows a device.** In **Dispositivi**, the
filter and the detail card now use the same local HA status. The panel
distinguishes a missing entity from an unavailable one and a device with
no HA reference. Check the publishing instance before removing a device.

**Review configuration changes by hand.** ASM shows proposed edits to
`alexa.yaml` and `configuration.yaml`. It no longer applies those edits or
requests targeted adoption. Use your existing Smart Home discovery process
and refresh ASM to check the result.

**Check lights after power returns.** Composite lights use standard Home
Assistant actions and state reports, including Matter bulbs. The controller
allows up to two minutes for a Matter bulb to report after power returns.
A later off command takes priority. A previous reading can remain visible
as history. Check the light before repeating an unconfirmed command.

## Before upgrading from 0.1.0

- Back up HA and pause automations that submit changes. Keep copies of
  your templates, reports, policy files and area mappings.
- For a custom report directory, review the [fixed policy locations](../MIGRATION.md#reports-and-policies)
  and confirm the review in **Configure** when requested. Move any reports
  from `www` to private storage. Old copies require manual cleanup.
- Update service calls that expect YAML writes, a custom policy path or
  targeted adoption. Regenerate plans after upgrading. The [service
  reference](RIFERIMENTO_SERVIZI_IT.md) documents all 60 actions.
- Check AMP compatibility if installed. ASM declares
  `alexapy>=1.40.0,<1.43.0`. AMP 5.24.1 and 5.27.2 use versions in this range.

## First check after restarting

1. Open ASM from the **Home Assistant sidebar** with an administrator
   account. A bookmark to the internal HTML page cannot supply the HA session.
2. In **Casa**, read the catalog. Check the account and devices before
   comparing rooms with Home Assistant.
3. Inspect a familiar device. Try a room simulation or cancel a preview
   before its final confirmation. Use **Attività** to review previous results.

## Verification and limits

The [HA OS sidebar checks](VERIFICA_PANNELLO_IT.md#fase-26n--pannello-su-home-assistant-os)
covered an existing Amazon registration, inventory, navigation and a
cancelled rename. Separate [installation and rollback tests](AI_HANDOFF.md#phase-26j--fresh-installation-migration-and-rollback)
used a lab instance. These tests predate the final documentation package.
After publication, [Marketplace checks on Core 2026.12.2](AI_HANDOFF.md#phase-26r--marketplace)
verified both a fresh installation without AMP and an upgrade from
0.1.0 using the custom repository. Amazon interfaces
are unofficial and may change. Even a test installation can change your
Alexa account, so start with read-only checks.

For a failed upgrade, follow the [restore procedure](../MIGRATION.md#rolling-back-an-upgrade).
Never attach Amazon URLs, tokens or unredacted reports to issues.

[Illustrated manual](MANUALE_UTENTE_IT.md) · [Changelog](../CHANGELOG.md) · [Support](../SUPPORT.md)
