# 04 — Model routing and review

Bots should not all run on the same model, and should not all run on the most
expensive one. Route by *type of work*, and write the routing down.

## Route by work, not by status

| Work | Route to | Escalate to |
|---|---|---|
| File work, short summaries, small scripts, routine ops | the cheapest capable model | a mid-tier model |
| Long documents, research, most coding | a strong general model | the frontier model |
| Frontend, UI, screenshot or image review | a vision-capable model from a different maker | the strongest vision model |
| Translation | a model strong in that language pair | the frontier model |
| Public writing in the owner's voice | the strongest prose model, then a second one to compare | — |
| Architecture, security, high-stakes legal or finance | the strongest reasoning model, plus a second family | — |

Fill the model names during intake, from what you actually have access to. Do not
put a model in this table you have not run once.

## Two tiers of review

1. **Coding and architecture** — checked by a model from a **different family** from
   the author before it is merged or shown as final. A second session of the same
   model is not a review. The full pipeline is in `07-engineering-and-release.md`.
2. **Marketing, including visuals** — reviewed by **two distinct** models, neither of
   them the author: one from a different family, and one more senior than the
   author. Visual reviewers must be able to see images. The pipeline is in
   `08-marketing-review.md`.

Reviewers also check the brand rules in `05-names-and-brands.md` — and must not
flag a connection the owner has allowed.

A review that returns no findings on work with obvious problems is a failed review,
not a pass. Seed a known defect and check the reviewer catches it.

## Data rule — decide before routing

Some data must never reach some providers. State it as a list:

- **May go to any provider:** public information, marketing copy, open-source code.
- **May go to named providers only:** client work, internal documents.
- **May go to no hosted provider:** legal records, financial accounts, health
  information, personal identifiers, anything under an NDA.

Route the confidential class to a provider you would defend in a client
conversation. If no such provider exists, the work is done by a human — not by a
cheaper model.

The data rule overrides cost. If a task mixes classes, strip or anonymise the
sensitive part first, or run the whole task on a provider cleared for it.

## Handing work to a sub-agent

Bots manage; sub-agents do the hands-on work (`02-operating-rules.md`, rule 1).
Offloading it to headless coding or writing agents on the bot's own computer
keeps the bots' own usage, and cost, down.

- **Where.** The bot's own computer first, with a working folder per task. The
  owner's local machine only as the backup, said out loud when used. Skills and
  protocols refer to these by role and never name a specific machine. Installers
  and admin prompts need the owner.
- **When.** Skip it for a task that takes a step or two.
- **Brief.** Goal, input files or facts, constraints (including the data rule),
  the exact output file, and the check for success. No secrets in the brief.
- **Run headless**, writing into the task folder.
- **Review the output yourself** before using or showing it. If it falls short,
  retry once with a sharper brief; if it still falls short, move up a tier.
- **Log** the model used and the result in the task notes.

A sub-agent never sends, posts, pays, deletes, merges or deploys, and never
receives a credential.

## Rules

1. **Independence is by family**, not by product name. Two models from one maker are
   one family.
2. **No silent substitution.** If the assigned model is unavailable, the work is
   blocked until a named stand-in is approved.
3. **Escalation is announced and recorded** — which role needed it, and why the
   cheap route was insufficient.
4. **Pin the model per bot** in `settings.json`. An unpinned bot silently follows
   whatever the default is, and the routing table quietly stops being true. If the
   platform has no per-bot pin, keep this table in one shared instruction every bot
   loads, and pin the model per sub-agent run instead.
5. **Review the routing every few weeks.** Models change price and capability faster
   than org charts.
