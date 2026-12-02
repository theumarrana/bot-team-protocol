# Bot team protocol — generic kit

A complete, brand-neutral protocol for running a team of AI bots that act on
behalf of one person and their company: who does what, what requires approval,
which model does which work, and how the accounts are wired.

Written to be handed over. Nothing here names a company, a person, or an account.
Every organisation-specific fact is a question, not an assumption — and asking
those questions is the **first** thing the kit does.

## Start here

1. Read `INTAKE.md`. It is the questionnaire.
2. Answer it, in writing, before creating a single bot.
3. `protocols/01-intake-gate.md` explains why nothing should happen first, and what
   to do when an answer is missing.
4. Then read the rest of `protocols/`, pick your bots from
   `archetypes/README.md`, and build.

## What this kit contains

| Path | Purpose |
|---|---|
| `INTAKE.md` | The questionnaire: company, personal brand, team, surfaces, data rules, approvals, platforms, hosting |
| `protocols/01-intake-gate.md` | The rule that nothing is created, connected or scheduled before intake is answered |
| `protocols/02-operating-rules.md` | Standing rules, what needs approval, and how work is released |
| `protocols/03-connectors-and-credentials.md` | Account wiring, credential hygiene, who holds which login |
| `protocols/04-model-routing.md` | Which model does which work, and the independence rule for review |
| `protocols/05-names-and-brands.md` | Naming bots, brand boundaries, and personal data |
| `protocols/06-hosting-and-channels.md` | Where bots run and where they talk to you |
| `archetypes/README.md` | 23 bot archetypes: what each owns, and what it must not do |
| `template/` | The five files a bot is made of, with the questions to answer in each |

## The five rules that matter most

1. **Intake before implementation.** A bot built on assumed answers will confidently
   do the wrong thing for months.
2. **Bots are managers, not labourers.** They hold decisions, approvals, logins and
   anything irreversible. Sub-agents do research, drafting and processing, and never
   receive credentials.
3. **Nothing sends, posts, pays, deletes, merges or deploys without an explicit yes.**
4. **A reviewer must be a different model family from the author.** A second session
   of the same model is not a review.
5. **Secrets are references, never content.** Never paste a password, key or OTP into
   a bot, a document, a repository or a chat.

## Layout of a bot

Each bot is one folder:

```
bots/<slug>/
  profile.md        # who it is, what it owns, what it must not do, who it reports to
  profile.json      # the platform's own profile record
  settings.json     # non-secret settings, including the pinned model
  connectors.md     # which accounts it uses (names only, never credentials)
  routines.md       # prompts, schedules and triggers, written out in full
  soul.md           # its voice and judgement, in its own words
```

If `soul.md` is missing, the bot can follow instructions but cannot make judgement
calls that sound like anyone in particular. Write it.

Copy `template/bot/` for each one — the five files with the questions to answer in
order: profile, soul, connectors, routines, settings.

## Licence and reuse

MIT — see [LICENSE](LICENSE). Adapt freely, inside your organisation or outside it.

If you republish an altered copy, keep the safety rules intact. A version that
removes the intake gate or the approval list is worse than none, because it looks
like this one and behaves like an unguarded bot team.
