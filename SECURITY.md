# Security policy

The **0.2.0 candidate** and **0.2.0-beta.1** use separate Amazon sign-in
and manual configuration edits. Published **0.1.0** uses Alexa Media Player
(AMP) session material and supports direct changes to user YAML.
Review the [migration checklist](MIGRATION.md) before upgrading.

## Amazon access in 0.2.0 and its beta

- Link one Amazon account through ASM or stay local. Enter passwords
  and verification codes only on Amazon. Never share the sign-in link
  or the full return URL, even in a screenshot.
- Treat the ASM config entry and Home Assistant backups as credentials.
  ASM stores its own Amazon refresh token and registration identifiers.
  It does not import credentials, two-step secrets or cookies from AMP.
- Keep the existing entry when upgrading. If the beta was linked, verify
  the session and household with a fresh inventory before signing in again.
  Use the same Amazon site and account for renewal.
- Reloading an entry preserves its registration. Removing a linked entry
  requests deregistration from Amazon. Replacing a sign-in also attempts
  to revoke the displaced registration. If cleanup fails, Home Assistant
  logs a warning. Review the registered devices in your Amazon account
  and remove only the unused registration you can identify.
- Removing the local entry cannot guarantee remote revocation during an
  outage. Restoring a backup does not reactivate an invalidated registration.
- Reports, logs and support attachments may reveal household details.
  Keep them private and remove sensitive fields before sharing.

## Reporting a vulnerability

Use **Security → Report a vulnerability** on GitHub if available. Otherwise
use a private contact channel provided by the maintainer. If neither is
available, request a private contact without posting any vulnerability details.
Keep security reports out of public issues, discussions and pull requests.

Describe the affected version, what you expected and the observed behavior
using synthetic data. Reports are handled on a best-effort basis during
testing, with no guaranteed response time.

## Redaction checklist

Remove the following from any shared material.

- Sign-in links, return URLs, cookies, tokens, authorization headers and session files.
- Email addresses, account identifiers, endpoint IDs, appliance IDs and group IDs.
- Real device and room names, addresses, local paths and network details.
- Raw Amazon payloads and report files from your configured output directory.
- Identifying information in screenshots, document metadata and embedded links.

Keep complete reports on your own system. Review even redacted diagnostics
before sharing. Provide a minimal synthetic example whenever possible.

## Access and changes

- Restrict access to trusted Home Assistant administrators. Public exposure
  of the API or integration panel is unsupported.
- The sidebar, HTTP data, actions and user-initiated service calls require
  an active administrator. The HTML and JavaScript for the sidebar are
  public static resources while ASM is loaded. They contain no account or
  report data. The sidebar delegates requests to HA's `fetchWithAuth`.
  It allows only panel reads and JSON action requests on the same origin.
  The server independently checks access on each protected route.
  Removing the last active configuration hides the sidebar and disables the
  handlers. Check for an explicit YAML declaration if ASM remains active.
- Store reports in a private folder. ASM rejects the web-served `www`
  directory. An upgrade leaves existing files in place. Review old exports,
  public links and backups separately. A failed or partial policy preview
  cannot replace an ASM policy. Configuration edits remain manual.
- HA users with entity access can still read status and aggregate counts.
  The current integration omits file paths and detailed report attributes
  from all 19 diagnostic entities. Existing recorder data, backups and exports
  can retain old attributes. Review those separately before sharing.
- The service guard checks for an active account. Home Assistant contexts
  with no user ID are trusted internal calls, including automated tasks.
  Missing contexts are rejected. Limit who can edit automations and scripts.
- A panel write requires an unambiguous account, a current proposal no older
  than 24 hours and a single-use preview valid for five minutes. It binds the
  user, client, account, plan revision, action and cloud target. The browser
  persists selection references and a per-tab flag for interrupted submissions.
  Reloading discards preview credentials. Using a preview invalidates equivalent
  previews for the same user, account, plan, action and target.
  Direct services keep their own confirmation rules and bypass the UI queue.
- Within one Core process, administrative calls with `execute: true` reject
  a concurrent write while a handler is running. Master lights have their
  own per-pair control. Separate steps can still be interrupted. After a
  lost reply, read the device and both room memberships before retrying.
- Review proposed changes first. Direct calls such as renaming a device
  use `execute: true` alone. Other actions, including deletion, require
  `confirm: true` as well. The panel requires `EXECUTE` for execution.
  These flags record intent. They do not authenticate the caller.
- ASM proposes manual changes to user YAML. Review the diff
  and back up your files before editing. ASM writes its own policies only
  to `<config>/alexa_surface_manager/ignore.yaml` and
  `<config>/alexa_surface_manager/semantic_devices.yaml`. The report
  directory has no effect on those paths.
- Report any bypass of an action's documented checks, exposure of secrets,
  access to another integration's credentials or unauthorized changes during
  setup, reload or removal.

Changes to Amazon's private interfaces can cause ordinary compatibility
failures. Report these through [support](SUPPORT.md) unless they expose
sensitive data or cause unauthorized access or changes.
