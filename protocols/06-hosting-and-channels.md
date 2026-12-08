# 06 — Hosting and channels

## Where bots run

- **Each bot's own computer is the primary host**, for the bot and for the
  sub-agents it runs.
- **The owner's local machine is the backup**, used only when the bot's own
  computer cannot do the job (it is unreachable, or the work needs something only
  the owner's machine has, such as the owner's personal cloud storage). Say so
  when you use it.
- **Refer to machines by role, never by name.** Skills, protocols and souls say
  "the bot's own computer" or "the owner's local machine". Which physical machine
  that is lives in the platform's settings, so replacing a machine never means
  editing every skill.
- **Installs and admin prompts need the implementor.** A bot may prepare a command;
  it may not run an installer or accept an elevated prompt on its own.
- **Secrets live on the host**, in the platform's secret store or environment. Not
  in the repository, not in a prompt.

## Where bots talk to people

- **An explicit allowlist is mandatory.** Without one, either nobody can reach the
  bots or everybody can. Both are wrong.
- **Private by default.** Cost, system detail and internal naming belong in a
  private channel, not one with guests.
- **Mention rules.** In shared channels a bot should answer only when named; in a
  direct message it answers normally. Threads beat channel noise.
- **One channel per job.** A channel per domain, with the domain's rules pinned in
  it, beats one channel where everything happens.
- **Quiet hours and a kill switch**, written down. A bot that cannot be silenced
  will eventually be muted entirely, which is worse.

## Shared context store

If bots share state — a roster, a queue, a decision log — then:

1. **One writer per file.** Concurrent writers lose data silently.
2. **Humans review before it becomes truth.** Route changes through a review step,
   not straight into the store.
3. **Versioned.** The store is text in a repository, so history is recoverable.
4. **Never the only copy of a secret.** The store holds references and decisions,
   not credentials.

## Handover

Every bot keeps a handover note: what it owns, what it did last, what is blocked,
and what the next session should do first. Written for someone who has never seen
this team.

A team that cannot be rebuilt from its own documents is a team that will be rebuilt
from memory, badly.
