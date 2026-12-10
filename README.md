# Bot team protocol

A free, organisation-free protocol for running a **team of AI bots** that act for
one person and their company: who does what, what needs approval, which model does
which work, and how the accounts are wired.

Download it, answer the intake, and you have a working team — not a pile of
prompts. Nothing in this repository names a company, a person, an account or a
machine. Every specific is a question, and asking those questions is the first
thing the kit does.

## The problem it solves

Most bot setups fail the same way. A bot is given broad access, no boundaries and a
plausible-sounding brief, so it fills the gaps with invention — a company it assumes
you are, an audience it assumes you want — and then acts on all of it with total
confidence. The output reads well, which is why nobody catches it for weeks.

This kit closes that gap in three ways: **intake before implementation**, **an
explicit "must not" for every bot**, and **a named approval for anything that
sends, posts or pays**.

## Who it is for

- A company running several bots on a bot platform (Grok Bot shaped: each bot has a
  profile, a soul, connectors and routines).
- A founder with one company brand and one personal brand, where the line between
  the two is a written rule — walled, or connected on stated terms.
- Anyone who already has bots and no written rules for them.

It is not a framework, a library or a hosted service. It is a protocol plus
templates, and it works with whatever models you already have.

## What it does — and does not

| It does | It does not |
|---|---|
| Define 24 bot roles with owned outcomes and hard limits | Write your marketing copy or run your social accounts for you |
| Ask the questions that prevent invented facts | Assume your brand, audience or competitors |
| Set a per-action approval list | Replace your judgement on what to publish |
| Route work by model family and require independent review | Require a specific vendor or subscription |
| Give you a file layout each bot is built from | Ship a runtime, an SDK or an API |

## The bots available

Twenty-four roles. **Start with four or five.** A team built to full size on day
one is a team of idle bots holding credentials.

Defaults below are placeholder slugs — rename them freely (§ Naming your bots).

### Coordination

| Slug | Role | Owns | Add it when |
|---|---|---|---|
| `coordinator` | Chief of Staff | Coordination, QA, shared context, connector setup, advice between roles | Almost always — it stops work falling between bots. Without it, the owner coordinates |
| `assistant` | Executive Assistant | Calendar, logistics, inbox after approval, direct questions, reminders | You have more than a handful of meetings a week |

### Brand and content

| Slug | Role | Owns | Add it when |
|---|---|---|---|
| `personal-brand` | Personal Brand Lead | The owner's personal posts and content plan | The owner has a personal brand separate from the company |
| `community` | Community Engagement | Outbound comments and engagement as the owner | The personal brand needs active participation, not just posting |
| `visual` | Visual Production | Images and video to a brief | You publish visuals more than occasionally |
| `brand-lead` | Brand Lead (one per product) | One product's voice, content and audience end to end | You have two or more distinct products that need different voices |

### Marketing

| Slug | Role | Owns | Add it when |
|---|---|---|---|
| `marketing-lead` | Marketing Lead | Positioning, content, campaigns, demand; leads the marketing roles | Marketing is a standing function, not an occasional project |
| `social` | Social Execution | Posting the plan on the company's channels | You post on more than one channel regularly |
| `offsite-seo` | Off-site SEO and Authority | Links, digital PR, listings after approval | Search or AI-answer visibility matters |
| `web` | Web and SEO | Site code, publishing, releases, on-site SEO | You own your website |
| `research` | Research and Synthesis | Long research, competitor teardowns, digests | You make decisions that need external evidence |

### Revenue

| Slug | Role | Owns | Add it when |
|---|---|---|---|
| `sales` | Sales and BD | Pipeline truth, outreach, discovery, proposals | You sell anything with a conversation in it |
| `delivery` | Delivery and PM | Signed projects: intake, plans, status, escalations, the tracker | You have more than one active client project |
| `support` | Customer Support | The support inbox, within a stated scope | Customers email you |

### Back office

| Slug | Role | Owns | Add it when |
|---|---|---|---|
| `strategy` | Strategy | Portfolio bets, positioning, build-or-buy | You are deciding what to do next, not just executing |
| `analytics` | Analytics and Compliance | Metrics, reporting, compliance posture, spend review | You have numbers worth watching monthly |
| `finance` | Finance Ops | Invoicing, books, filing | Money moves regularly |
| `legal` | Legal | Documents, filings, licences, personal legal matters | Contracts and filings are a recurring chore |
| `people` | HR and Ops | Hiring, onboarding, internal process | You have a team to run |
| `records` | Records and Archive | Recovering and organising records from closed entities | You have history to keep straight |
| `personal-finance` | Personal Finance | The owner's private finances, standing alone | You want personal money handled separately from company money |

### Engineering

| Slug | Role | Owns | Add it when |
|---|---|---|---|
| `engineering` | Engineering Lead | Scope, worker briefs, the review pipeline, final acceptance — never the code itself | You ship software |
| `infra` | DevOps and Infra | Infrastructure, deploy pipelines, domains, DNS, secrets plumbing | You run production infrastructure |
| `erp` | ERP Functional Owner | ERP configuration and data model | You run an ERP |

Full detail — what each owns, what each **must not** do, and who it reports to —
is in [`archetypes/README.md`](archetypes/README.md).

## How it works

```text
INTAKE  →  team of bots  →  routines  →  approvals  →  done
  │            │               │            │
  │            │               │            └── anything that sends, posts or pays
  │            │               └── scheduled work with a failure path
  │            └── one folder per bot, six files
  └── questions before anything is built
```

1. **Intake.** [`INTAKE.md`](INTAKE.md) asks about your company, personal brand,
   team, surfaces, data rules, approvals, platforms and review. Nothing is built
   until the hard-floor sections are answered.
2. **Choose and name your bots** from the table above. A setup assistant lists
   every role with what it needs and depends on, asks which to import and what to
   call each one, then builds only those
   ([*Importing only the bots you need*](archetypes/README.md#importing-only-the-bots-you-need)).
3. **Build each one** from [`template/bot/`](template/bot/), six files. The soul
   stays high level; every procedure goes in the bot's `protocol.md`.
4. **Connect accounts** by name, never by secret. The owner signs in.
5. **Add routines** only for work that genuinely repeats, each with a schedule, a
   delivery target, a failure alert and a kill switch.

## Quick start

With an assistant: clone the repository, then ask it to *"set up this bot team
for me"*. It should run the intake, show the bot catalogue, and ask which bots
to import and what to name them before it creates anything.

By hand:

```bash
git clone https://github.com/theumarrana/bot-team-protocol.git
cd bot-team-protocol

# 1. Answer the questionnaire, in your own document
$EDITOR INTAKE.md

# 2. Create each bot you chose, under the slug you chose (a new, unused one)
SLUG=your-chosen-slug
mkdir -p bots && mkdir "bots/$SLUG" && cp -r template/bot/* "bots/$SLUG/"
# the second mkdir fails if that bot already exists, so nothing is overwritten

# 3. Fill it in — profile before soul, connectors before routines
$EDITOR "bots/$SLUG/profile.md"
```

Then read [`protocols/02-operating-rules.md`](protocols/02-operating-rules.md) before
you give any bot an account.

## Naming your bots

The slugs above are defaults, chosen to be obvious rather than clever. Rename them.

- **One name per bot, forever.** Renaming splits memory, logs and account ownership.
- **A slug and a display name.** `finance` in folders and config; *Finance Ops* in
  conversation.
- **No runtime suffixes.** `marketing-v2` ages badly; `marketing` does not.
- **Never name a bot after a person** — including the owner. It reads as
  impersonation to everyone outside the team.
- **Pick names you can say in a meeting** without explaining them.

If you rename, update the bot's folder, its `profile.md`, and anything that
addresses it by name or id — souls, routines, handoffs and your copy of the
protocols. Full guidance: [`protocols/05-names-and-brands.md`](protocols/05-names-and-brands.md).

## Built for Grok Bot

The kit assumes a platform where each bot has a **profile**, a **soul**, a set of
**connectors** and a set of **routines** — the model Grok Bot uses. The six files
in `template/bot/` map onto that directly:

| File | Grok Bot equivalent |
|---|---|
| `profile.md` | The bot's profile description: role, ownership, limits |
| `soul.md` | The bot's soul — voice, judgement, refusals (condense it if the profile field has a length cap) |
| `protocol.md` | How the bot works: procedures, tools, models, where work runs. Load it as bot-level skills or a file the soul points to, never pasted into the soul |
| `connectors.md` | Which accounts the bot can reach, and at what access level. Bot-level connectors, vault items and skills add on top of the shared ones; they do not replace them |
| `routines.md` | The routines and their prompts, schedules and delivery |
| `settings.json` | Non-secret settings, including the pinned model |

Any platform with those four concepts can use this unchanged. Anything that has
only a system prompt loses the boundaries, which is the part worth keeping.

## Safety model

Five rules carry most of the value:

1. **Intake before implementation.** An unanswered intake does not produce a
   cautious bot; it produces a confident one.
2. **Bots are managers, not labourers.** They hold decisions, approvals and logins.
   Sub-agents do research and drafting, and never receive credentials.
3. **Nothing sends, posts, pays, deletes, merges or deploys without an explicit
   yes** for that specific action.
4. **A reviewer must be a different model family from the author.** A second session
   of the same model is not a review. Only the owner merges code to production.
5. **Secrets are references, never content.**

Two habits keep the rules true as the team grows: **souls stay high level** (who
the bot is; procedures live in its `protocol.md`), and **nothing names a specific
machine** (work runs on the bot's own computer, with the owner's local machine as
the backup).

## Contents

| Path | Purpose |
|---|---|
| [`INTAKE.md`](INTAKE.md) | The questionnaire, and what breaks if a section is skipped |
| [`protocols/01-intake-gate.md`](protocols/01-intake-gate.md) | The rule that nothing is built before intake |
| [`protocols/02-operating-rules.md`](protocols/02-operating-rules.md) | Standing rules, approvals, draft → reviewed → released |
| [`protocols/03-connectors-and-credentials.md`](protocols/03-connectors-and-credentials.md) | Account wiring, credential hygiene, shared and bot-level settings, data locality |
| [`protocols/04-model-routing.md`](protocols/04-model-routing.md) | Route by work type; independent review |
| [`protocols/05-names-and-brands.md`](protocols/05-names-and-brands.md) | Naming, brand boundaries, where each brand's files are stored, personal data |
| [`protocols/06-hosting-and-channels.md`](protocols/06-hosting-and-channels.md) | Where work runs (by role, never by machine name), channels, allowlists, shared context |
| [`protocols/07-engineering-and-release.md`](protocols/07-engineering-and-release.md) | Engineering Lead, review pipeline, mobile testing, loop rule, release split |
| [`protocols/08-marketing-review.md`](protocols/08-marketing-review.md) | Brief, draft, two-model review and per-item approval for public work |
| [`archetypes/README.md`](archetypes/README.md) | All 24 roles with limits and reporting lines |
| [`template/`](template/) | The six files a bot is made of, with the questions to answer |
| [`HISTORY.md`](HISTORY.md) | Dated decisions, newest first. Not current truth — kept so the reasons survive |
| [`tools/validate.py`](tools/validate.py) | The check CI runs: required files, slug parity, dead links, unfilled placeholders, secrets |

## Contributing

Run the validator before opening a pull request — CI runs the same thing:

```bash
python3 tools/validate.py
```

It checks that every required file exists, that the README catalogue and the
archetype table list the same bots, that every relative link resolves, that no
unfilled placeholder — angle-bracket or double-brace — reached a shipped document,
and that no secret-shaped string is committed. `template/` is exempt from the placeholder check,
because placeholders are its contents.

Two conventions it enforces, both learned the hard way:

- **Unknowns get a marked `TODO(implementor):`**, never an invented value. A guess
  reads as a decision to whoever implements it next.
- **History goes in [`HISTORY.md`](HISTORY.md), not in this file.** A README that
  accumulates dated narrative stops being usable by the person rebuilding under
  pressure — which is the person it exists for.

## Licence

MIT — see [LICENSE](LICENSE). Adapt freely, inside your organisation or outside it.

If you republish an altered copy, keep the safety rules intact. A version that
removes the intake gate or the approval list is worse than none, because it looks
like this one and behaves like an unguarded bot team.
