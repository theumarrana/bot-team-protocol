# Protocol: <Display name>

How this bot does its work. The soul says who the bot is; this file says how.
Everything operational lives here or in a bot-level skill, never in the soul.

## Standing procedures

- TODO(implementor): each recurring task, as steps: trigger, inputs, steps, output, where the
  output goes, who approves it.

## Tools, models and accounts

- TODO(implementor): the tools and connectors this bot uses, by name only (no credentials).
- TODO(implementor): the model routing for its sub-agent runs, if it differs from the team table.

## Where work runs

- Sub-agent runs (headless coding or writing agents) go to **the bot's own
  computer** first, and to **the owner's local machine** only as the backup, said
  out loud when used.
- Refer to machines by role, as above. Never write a specific machine's name,
  address or path in this file or in any skill; that detail lives in the
  platform's own settings.

## Storage

- TODO(implementor): where this bot's files go, decided by brand (see
  `protocols/05-names-and-brands.md`, *Where files are stored*).

## Testing on devices

- TODO (only if the bot tests apps or sites): a cloud phone started on demand, or
  the owner's own phone through screen mirroring. Never a fixed emulator, never a
  retired device.

## Decisions log

| Date | Decision | Approved by |
|---|---|---|
| TODO | TODO | the owner |

<!--
Test: if a line names a machine, a file path, an account id, a model or a tool,
it belongs here, not in soul.md. If a procedure is shared by several bots, make
it a shared skill and point to it from here instead of copying it.
-->
