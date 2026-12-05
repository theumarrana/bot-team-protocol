# 01 — Intake gate

The first thing this kit does is **ask**, not build.

## The rule

Until `INTAKE.md` is answered, a bot may:

- read public information,
- draft in a scratch space,
- ask clarifying questions,
- and nothing else.

It may not create a bot, connect an account, schedule a routine, send a message,
publish, or spend money.

## Why a gate and not a checklist

An unanswered intake does not produce a cautious bot. It produces a confident one:
the model fills the gap with a plausible company, a plausible audience and a
plausible brand rule, then acts on all three. The failure is invisible for weeks
because the output looks well-written.

## How to run it

1. **Read the whole questionnaire before answering any of it.** Half the questions
   only make sense together — the data rules depend on the surfaces, the
   approvals depend on the team.
2. **Answer in writing**, in one document, owned by the implementor.
3. **Mark what you do not know.** "Unknown" is a valid answer and a useful one.
4. **Build only on answered sections.** Everything else waits.

## Shape of an intake session

```text
bot: I need eight things before I can build anything. I will ask them one section
     at a time, and I will not create a bot until sections 3, 4 and 6 — the
     hard floor below — are answered.
implementor: <answers sections 1 and 2>
bot: For section 3, here is every bot role: what it does, what it needs, what it
     depends on. Which do you want?
implementor: <picks>
bot: <flags any dependency or reporting line on a role not picked; offers to add
     it or have the owner stand in; settles shared surfaces>
bot: Should each bot keep its default name, or take one of yours?
implementor: <names; then answers the remaining sections>
bot: <restates what it understood, one line per section — including the team,
     names and stand-ins — and asks for correction>
implementor: <corrects>
bot: <confirms, then builds only the chosen bots>
```

Restating before building is not ceremony. It is the cheapest place to discover
that "our buyer is technical" meant a different buyer than the bot assumed.

## Partial intake

If the implementor cannot answer everything:

| Missing | Safe to proceed | Must wait |
|---|---|---|
| Company summary (§1) | public research, competitor notes | any writing in the company voice |
| Personal brand (§2) | everything company-side | any personal-account work |
| Team and names (§3) | — | creating bots |
| Surfaces (§4) | — | connecting accounts |
| Data rules (§5) | internal drafts | sending anything to a hosted model |
| Approvals (§6) | read-only routines | anything that sends, posts or pays |
| Platforms (§7) | local drafts | deploying or scheduling |
| Review (§8) | drafting | publishing anything external |

Sections 3, 4 and 6 are the hard floor: without them there is no team, no access,
and no safety.

## Re-running intake

Re-run it when: the company changes what it sells, a new personal brand appears, a
new bot joins, a new surface is connected, or a provider changes.

Keep the old answers. A diff between two intakes is the clearest record of how the
organisation actually changed.
