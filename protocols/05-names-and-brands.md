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
| May the company be named on the personal account? | A rule, not a judgement call, in either direction |
| Who posts on the personal account besides the owner? | Two writers on one voice is visible to readers |
| What must never be commented on? | Politics, competitors' failures, a customer's complaint, an industry tragedy |
| Who approves a personal post? | Always the owner, unless an editor is named |

Rules go in `bots/<slug>/profile.md` and are repeated in the dossier. A bot that has
to infer the brand boundary will eventually guess wrong in public.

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
