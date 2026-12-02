# 06 — Hosting and channels

## Where bots run

- **One primary host.** Write down which machine or service it is, and the working
  directory each bot uses.
- **A named fallback**, used only when the primary is unreachable — and say so when
  you use it.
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
