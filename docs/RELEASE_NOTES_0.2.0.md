# Alexa Surface Manager 0.2.0

**Candidate for the next regular release.** These notes describe the
frozen build. See the [installation guide](../README.md#installing-020)
for availability and package verification.

## What changes for you

- **From 0.1.0**, keep your configuration entry. ASM starts in local mode.
  Use **Reconfigure** to connect Amazon in ASM if you want to read the
  Alexa catalog. Alexa Media Player (AMP) is optional and keeps its own
  login. [Check your automations and policies before upgrading](../MIGRATION.md#upgrading-from-010).
- **From 0.2.0-beta.1**, keep your existing setup. After restarting,
  check your ASM session and read the catalog before trying to link the
  account again. [Upgrade checklist](../MIGRATION.md#upgrading-from-020-beta1).
- **New installation**, open ASM from the Home Assistant sidebar.
  Start in **Casa**. With Amazon linked, choose **Leggi dispositivi e
  stanze**, then compare with HA. In local mode you can prepare a
  composite light and open saved reports.

Back up HA and private reports before replacing files. Restart Home
Assistant after the update. If setup fails, follow the
[rollback procedure](../MIGRATION.md#rolling-back-an-upgrade).

## Changes to existing automations

- ASM shows the lines to edit in `alexa.yaml` and `configuration.yaml`.
  Even with confirmation, `apply_alexa_yaml_plan` cannot write those
  files. Update automations that expected a write or targeted adoption.
  Use the discovery process for your existing skill and read the catalog again.
- ASM writes policies only to `ignore.yaml` and `semantic_devices.yaml`
  inside `alexa_surface_manager/`. [Review custom folders](../MIGRATION.md#reports-and-policies)
  and regenerate plans before re-enabling changes.
- Composite lights use standard Home Assistant actions and reported states.
  Allow the bulb to reconnect after power returns. A previous reading can
  remain visible while the current state is unknown.
- ASM declares `alexapy>=1.40.0,<1.43.0` directly. Check compatibility
  if another integration also pins this library.

## Since the public beta

The five sections have labeled icons and follow the HA light or dark mode.
**Casa** marks older sessions, prevents duplicate analyses and explains
a failed read next to the button. Opening devices on a touch screen leaves
the keyboard closed until you select the search field. Report navigation
returns to the start of the view.

The first physical repair plan and cleanup after an early startup failure
avoid importing modules on the event loop. Report lookup runs in executor
jobs. The [validation record](AI_HANDOFF.md#phase-26s--020) distinguishes
local checks from Marketplace tests on the previous build.

## Limits

Amazon interfaces are unofficial. A room simulation estimates possible
targets. It cannot verify how an Echo understood a spoken command. An
uncertain write may have succeeded. Refresh the device before retrying.
Keep Amazon redirects, credentials and raw reports out of issues.

[Manual](MANUALE_UTENTE_IT.md) · [Service reference](RIFERIMENTO_SERVIZI_IT.md) · [Support](../SUPPORT.md)
