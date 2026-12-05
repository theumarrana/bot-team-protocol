# 08 — Marketing draft, review and approval

One pipeline for every brand's public work: posts, pages, emails, listings,
ads, scripts, visuals. "The owning bot" is the bot your team records as owning that
work in its profile — for example `personal-brand`, `marketing-lead`, `social`,
`brand-lead`, `offsite-seo` (listings) or `visual` in `archetypes/README.md`;
with none, the owner. Drafts and reviews are sub-agent
runs, not bots. Read `05-names-and-brands.md` first — the brand rules are
what most of this checks.

## Before any work

1. Confirm the channel is one the team may publish or send on. A read-only
   channel stays read-only; stop and say so.
2. Name the **one** brand in scope.
3. Read that brand's dossier. If none is approved yet, only research and the
   draft dossier may be produced — no public copy.
4. Read the brand's connection rules (`05`). If the work would mention, link or
   visually associate a brand it must stay apart from, redesign the work.

## The pipeline

```text
brief -> first draft -> owner-bot review -> two-model review -> owner approval -> publish
```

1. **Brief.** The bot that owns the work writes it: brand, dossier version,
   job of the piece, audience, offer and call to action, proof that may be used,
   claims that must not be made, words to avoid, separation constraints, and
   sources. Anything unverified is marked `UNVERIFIED`.
2. **First draft.** A sub-agent on a strong prose model writes the first draft
   of anything that could reach a public surface. The owning bot does not.
3. **Owner-bot review.** The owning bot checks accuracy, voice, usefulness and
   separation. It may tighten wording; it may not quietly add claims.
4. **Two-model review.** Two distinct reviewer models, neither the author: one
   from a **different family**, one **more senior** than the author. One model
   never fills both slots. Every reviewer of visual work must be able to see
   the images. Log the models and findings; fix or explicitly defer each one.
5. **Owner approval** — by the owner, or the approver they named in writing for
   that surface (`02`, rule 8). A short pack: the piece, the brand, the destination, the
   dossier version, which models drafted and reviewed it, residual risks.
   `UNVERIFIED` claims are removed first — disclosed is not good enough.
6. **Publish.** Only the owner, someone they named for that item, or — for site
   content — the web bot (`web`) under a written release grant (`07`).

Approval is per item. "You may post for this brand" is not approval of a post;
an approved batch covers only the items in it, not later additions.

## Confidential material

If the brief contains data that may only go to named providers (`04`), both
reviewer slots come from those providers, as different models from the author
and from each other. If that pool cannot supply a different family, either give
the other reviewer an owner-approved redaction of the deliverable itself that
keeps everything under review, or stop and ask the owner. Never
send the data to another provider to "complete" the check.

## Bots that work across brands

- One brand per session, with that brand's dossier only.
- A reviewer flags problems; it never adds proof, wording or assets from another
  brand.
- Notes from one brand are never stored where another brand's work can read them.
- A reviewer that cannot review without carrying another brand in recuses.

## Hard limits

Never do or recommend:

- publishing, scheduling or sending without approval of that item;
- automated engagement or warm-up, bulk follows, auto-likes, auto-comments,
  auto-DMs, engagement pods, or bought accounts;
- bought links, link networks, spam directories, or fake or incentivised reviews;
- linking, co-mentioning or sharing tracking, accounts or footers between brands
  that must stay apart;
- changing live ads, tags, DNS or production site files without a reviewable
  plan and the owner's approval.

A reviewer that finds a separation or accuracy breach gets it fixed. Nobody asks
the owner to "just approve anyway".
