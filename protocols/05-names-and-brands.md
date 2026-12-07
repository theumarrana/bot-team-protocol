# 05 — Names, brands and personal data

## Naming the bots

- **One name per bot, forever.** Renaming splits memory, logs and account
  ownership. If a bot's job changes, change its profile, not its name.
- **A slug and a display name.** `slug: finance-ops`, display `Finance Ops`. The
  slug is what appears in folders, config and logs.
- **No runtime suffixes.** `marketing-bot` and `marketing-v2` both age badly;
  `marketing` does not.
- **Don't name a bot after a person** — including the owner. It reads as
  impersonation to everyone outside the team.
- **Pick names you can say out loud** in a meeting without explaining them.

## Brand boundaries

Every bot needs one answer to: *whose voice is this?*

| Question | Why it matters |
|---|---|
| Is this the company account or the personal one? | The single most common and most damaging mix-up |
| May the company be named on the personal account? | A rule, not a judgement call, in either direction — see *Walled or connected* below |
| Who posts on the personal account besides the owner? | Two writers on one voice is visible to readers |
| What must never be commented on? | Politics, competitors' failures, a customer's complaint, an industry tragedy |
| Who approves a personal post? | Always the owner, unless an editor is named |

Rules go in `bots/<slug>/profile.md` and are repeated in the dossier. A bot that has
to infer the brand boundary will eventually guess wrong in public.

## Walled or connected

Every pair of brands has one written setting. Decide it per pair, not once for
the whole portfolio. Keep the full map in one owner-only record: listing a walled
pair inside either brand's files is itself a trace. Each dossier carries only its
own side — which brands it may reference, and how — and never names the brands
it is walled from. A brand with no permitted references at all says "no
cross-brand references" and nothing more.

| Setting | What is allowed |
|---|---|
| **Walled** | Nothing: no mention, link, tag, shared footer, shared tracking or "from the same team" line |
| **Per item** | A mention or link only with the owner's approval of that specific item |
| **Links only** | The sites may link each other; posts and replies do not name or tag the other brand |
| **Fully connected** | Links, mentions and tags in either direction |

- **A connection is not a breach.** Once the owner allows one, reviewers and
  brand scans must not flag it, and no brief asks for it to be removed. An
  allowed connection does not extend to any third brand.
- **A hard wall means never traceable**, not just never mentioned: branch names,
  commit messages, PR bodies, metadata, tracking, log names, plans and reports
  all count. Nothing from the walled side enters the other brand's files.
- **No combined views across walled brands** — no joint plan, calendar, budget,
  KPI register or report. One brand per message.
- **Connected is not the same as promoted.** A connection can carry limits on
  purpose. The common case: an owner employed full time elsewhere may let their
  personal brand reference their own company as **thought leadership** — what
  they built, learned or think — but never promote it for business: no offers,
  pitches, pricing, calls to action or lead generation on the personal account.
  Write the limit next to the setting, in the owner's words.

When the owner changes a setting, update every place a bot reads it — profiles,
dossiers, routines, shared instructions — in the same pass. A stale copy in one
bot's profile is how a reversed rule keeps being enforced.

## Where files are stored

Storage follows the brand, not the bot.

- **Personal-brand work** goes to the owner's personal cloud storage. If that is
  reached through the owner's local machine, the bot does it there under the
  backup rules in `06-hosting-and-channels.md`, not by copying the owner's
  account onto its own computer.
- **Company work** goes to the company's shared drive.
- Until the folders exist, keep work in a project folder on the bot's own
  computer and copy the deliverables across once they do. Write the decision in
  the bot's `protocol.md`.

## Keep brand rules generic

Shared protocols and skills state brand rules in general terms (walled,
connected, per item). The specific brands, people and settings live in the
owner-only record and each brand's dossier, never in a file every bot loads.

## Personal data

- **Personal finance, health and family data get their own bot**, with the strictest
  data rule, and never share a context store with company work.
- **No identifiers in shared surfaces**: no account numbers, no card details, no
  family names, no home address, no ID numbers, in any document a bot writes.
- **Strip before sending.** If a hosted model must see a financial or legal
  document, remove the identifying parts first — or use a provider cleared for it.
- **One person's private data is not team context.** A shared channel, a roster note
  or a shared store should never contain it.

## The brand dossier

Keep one short document per brand, and make every bot read it before writing
anything public:

- what the brand is for, in one line;
- who it speaks to;
- what it never says;
- three examples of writing that sound right, and one that sounds wrong.

Without that dossier, "match the brand voice" produces the average of the internet.
