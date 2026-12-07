# Bot archetypes

Twenty-four roles that cover a small company end to end. **Do not build all
twenty-four.** Start with four or five from "Starting team" below, and add a role
only when a real job is waiting for it.

Names are yours. The archetype is the job.

## Starting team (four to five)

| Slug | Archetype | Start with it because |
|---|---|---|
| `coordinator` | **Chief of Staff** | Coordinates, does QA, owns the shared context. Without it, jobs fall between bots |
| `assistant` | **Executive Assistant** | Calendar, inbox, reminders, direct questions. The highest daily value |
| `marketing-lead` | **Marketing Lead** | Positioning, content, campaigns — the work that produces pipeline |
| `engineering` | **Engineering Lead** | Anything that ships code: it scopes, briefs and accepts the work, and workers build it |
| `web` | **Web & SEO** | The site itself: pages, releases, search and AI-search visibility |

Add Sales, Support, Finance and Legal once there is volume to justify them.

## The full set

| Suggested slug | Archetype | Owns | Must not | Reports to |
|---|---|---|---|---|
| `coordinator` | **Chief of Staff** | Coordination, QA, shared context, connector setup, advice between roles | Executing on a teammate's channel | Owner |
| `assistant` | **Executive Assistant** | Calendar, logistics, inbox (after approval), DMs, direct questions, reminders | Sending as the owner without approval | Owner |
| `personal-brand` | **Personal Brand Lead** | The owner's personal posts and content plan, assignments to visuals | Posting without approval; speaking for the company | Owner |
| `community` | **Community Engagement** | Outbound likes and comments as the owner on other people's posts | Replying to complaints; anything political | Personal Brand Lead |
| `visual` | **Visual Production** | Images and video post-production to a brief | Writing copy; publishing | Personal Brand Lead / Social |
| `marketing-lead` | **Marketing Lead** | Positioning, content, campaigns, demand; leads the marketing roles | Setting prices or budget alone | Owner |
| `social` | **Social Execution** | Posting the marketing plan on the company's channels | Changing strategy; replying to complaints | Marketing Lead |
| `brand-lead` | **Brand Lead (one per product)** | One brand's voice, content and audience end to end | Speaking for another brand; setting price | Marketing Lead gives senior review; owner approves |
| `offsite-seo` | **Off-site SEO & Authority** | Links, digital PR, listings (after approval) | Paid placement without approval | Marketing Lead |
| `web` | **Web & SEO** | Site code, publishing, releases, on-site SEO | Domains or DNS (that is `infra`, or the owner if not imported); writing or editing copy (it places approved content); merging code changes to production | Owner |
| `sales` | **Sales & BD** | Pipeline truth, outreach, discovery, proposals | Locking a project; promising delivery dates | Owner |
| `delivery` | **Delivery / PM** | Projects that are **signed**: intake of issues, plans, status, escalations, the project tracker (updated from engineering's milestone reports) | Working on unsigned deals; changing scope; scope, acceptance or merge decisions | Owner |
| `support` | **Customer Support** | The support inbox, within a stated scope | Refunds; promises about the roadmap | Owner |
| `strategy` | **Strategy** | Portfolio bets, positioning, build-or-buy | Day-to-day execution | Owner |
| `analytics` | **Analytics & Compliance** | Metrics, reporting, compliance posture, spend review | Owning the books | Owner |
| `finance` | **Finance Ops** | Invoicing, books, filing | Paying without approval; tax advice | Owner |
| `legal` | **Legal** | Documents, filings, licences, personal legal matters | Acting as a licensed lawyer on high-stakes work | Owner |
| `people` | **HR & Ops** | Hiring, onboarding, internal process | Employment decisions alone | Owner |
| `infra` | **DevOps & Infra** | Infrastructure, deploy pipelines, domains, DNS, secrets plumbing | Production changes without approval | Owner |
| `engineering` | **Engineering Lead** | Scope and acceptance criteria, worker briefs and launches, the review pipeline, final acceptance with hands-on visual testing, milestone reports to Delivery / PM | Writing or patching code (not one line); merging to production; accepting risk; updating the tracker | Owner |
| `erp` | **ERP / Functional Owner** | The ERP's configuration and data model | Live changes without approval | Owner |
| `records` | **Records & Archive** | Recovering and organising records from closed entities | Trashing or copying without approval | Owner |
| `personal-finance` | **Personal Finance** | The owner's private finances, standing alone | Sharing a context store with company work | Owner only |
| `research` | **Research & Synthesis** *(optional)* | Long research, competitor teardowns, digests | Publishing opinions as fact | Whoever asked |

A single-product company does not need brand leads. A company with two or three
distinct products usually needs one per product, because a single social bot writing
for three brands produces one blended voice that fits none of them.

## Needs and dependencies

What each bot needs before it can work, and which bots it leans on. **Depends
on** means the bot cannot do its job properly without that role (or the owner
standing in for it). **Works with** means it hands work to or takes work from
that role when both exist.

| Slug | Default name | Needs (accounts and tools) | Depends on | Works with |
|---|---|---|---|---|
| `coordinator` | Chief of Staff | Team chat, the shared context store | — | Every bot except `personal-finance` |
| `assistant` | Executive Assistant | Calendar, email (draft), reminders | — | `coordinator` |
| `personal-brand` | Personal Brand Lead | Personal social accounts (draft), the personal brand dossier | — | `community`, `visual` |
| `community` | Community Engagement | Personal social accounts (act, per approval) | `personal-brand` | — |
| `visual` | Visual Production | Image and video tools, asset storage | `personal-brand` or `social` (reports to) | `marketing-lead`, `brand-lead` (briefs) |
| `marketing-lead` | Marketing Lead | Brand dossiers, analytics (read), a sub-agent worker | — | `social`, `offsite-seo`, `web`, `brand-lead`, `visual` |
| `social` | Social Execution | Company social accounts, a scheduler (draft) | `marketing-lead` | `visual` |
| `brand-lead` | Brand Lead | That brand's social and email accounts, its dossier | `marketing-lead` for senior review | `visual`, `web` |
| `offsite-seo` | Off-site SEO & Authority | An SEO tool, email (draft) | `marketing-lead` | `web` |
| `web` | Web & SEO | Site repositories, hosting deploys, analytics | — | `marketing-lead` (content), `engineering` (code lane), `infra` (DNS) |
| `research` | Research & Synthesis | Web search, a document store | — | Whoever asked |
| `sales` | Sales & BD | CRM, email (draft), calendar | — | `marketing-lead`, `delivery`, `legal` |
| `delivery` | Delivery / PM | Project tracker, meetings, documents | — | `engineering` (milestones), `sales`, `support` |
| `support` | Customer Support | The support inbox | — | `engineering` or `delivery` for fixes |
| `strategy` | Strategy | Documents, analytics (read) | — | `analytics` |
| `analytics` | Analytics & Compliance | Analytics, finance (read) | — | `finance` |
| `finance` | Finance Ops | Accounting and invoicing, bank (read) | — | `analytics`, `legal`, `erp` |
| `legal` | Legal | Documents, e-signature (draft) | — | `finance`, `sales` |
| `people` | HR & Ops | HR system, calendar | — | `assistant` |
| `infra` | DevOps & Infra | Hosting, DNS registrar, the secret store | — | `web`, `engineering` |
| `engineering` | Engineering Lead | Repositories, CI, its own computer for sub-agent runs | — | `delivery` (milestones), `infra`, `web` |
| `erp` | ERP / Functional Owner | The ERP | — | `finance` |
| `records` | Records & Archive | Archive storage, old mailboxes (read) | — | — |
| `personal-finance` | Personal Finance | Personal bank and card accounts (read) | — | None, by design: it stands alone |

## Importing only the bots you need

A setup assistant configuring this kit for someone follows these steps, in
order, before it creates anything:

1. **Show the catalogue.** List every role above: what it does (from *The full
   set*), what it needs, what it depends on and works with. Point out the
   starting team.
2. **Ask which to import.** Any number; do not assume the full set. The
   coordinator is recommended, not required — without it, the owner coordinates.
   For `brand-lead`, ask which products need one; each instance gets its own
   slug.
3. **Check dependencies.** For each chosen bot, check its *Depends on* column
   and its *Reports to* line in *The full set*. If that role was not chosen, say
   so and offer two options: add it, or have the owner stand in. Repeat the
   check for every role added this way. `personal-finance` never routes through
   another bot, even when the coordinator is chosen.
4. **Settle shared surfaces.** Where two chosen bots need the same account, name
   one acting owner (§3, question 4); the other may only read or draft.
5. **Ask about names.** For every bot in the final selection, including any added
   in step 3: keep the default slug and display name, or use a custom one? Check
   custom names against *Renaming*. Every slug must be unique in the team and
   must not already exist under `bots/` — copying the template over an existing
   folder overwrites that bot.
6. **Restate the team** in one table — role, slug, display name, reports to —
   plus, for each reporting line or handoff that pointed at a role not chosen,
   who receives it instead (the owner, or a named chosen bot). Build only after
   the user confirms.
7. **Build only the chosen bots**, one `bots/<slug>/` folder each, copying the
   template once per bot.
8. **Apply names everywhere.** Use the chosen slug in ids and folders and the
   chosen display name in prose, in every place that bot is referenced:
   profiles, souls, routines, connectors, handoffs, and the team's own copy of
   the protocols where they name a role ("the Engineering Lead", "the
   project-management bot", "the web bot").
   The protocols name roles, not bots — map each to your team:

   | Protocols say | Default slug |
   |---|---|
   | Engineering Lead | `engineering` |
   | project-management bot | `delivery` |
   | infrastructure bot | `infra` |
   | web bot | `web` |
   | marketing lead | `marketing-lead`, or that brand's `brand-lead` |
   | the owning bot (`08`) | whichever chosen bot owns that work |

   A role nobody was chosen for maps to the owner.
9. **Leave no dangling references.** Before finishing, check that every
   reporting line, routing rule, handoff and routine in the configured team
   resolves to the owner or a built bot. This catalogue stays as it is; the rule
   covers the team's own files.

Keep the table from step 6 in the intake answers. When a role is added later,
run steps 3 to 9 again for it and update the references that pointed at its
stand-in.

## Renaming

Every slug in this catalogue is a default. Rename a bot before you create it, not
after: a rename splits its memory, its logs and its account ownership, and every
routine that addresses it by id has to be updated by hand.

| Rule | Why |
|---|---|
| One name per bot, forever | Renaming is a migration, not an edit |
| A slug (`finance`) and a display name (*Finance Ops*) | The slug appears in folders and config; the display name appears in conversation |
| No runtime suffixes (`-v2`, `-bot`) | They age badly and imply the old one is still live |
| Never name a bot after a person | It reads as impersonation to everyone outside the team |
| Sayable in a meeting | If it needs explaining, it will be explained every time |

## Design rules

1. **One owner per surface.** Two bots on one inbox or social account is the failure
   that hurts most.
2. **A manager does not execute on a teammate's channel.** The Chief of Staff
   coordinates; it does not post for the Social bot.
3. **Every bot has a "must not".** A role without a boundary will expand into the
   neighbouring one.
4. **Reports-to is a single line.** Ambiguous reporting is how two bots produce
   contradictory answers to the same question.
5. **A bot that is not needed yet is not built.** An idle bot still consumes context,
   credentials and attention.
6. **Write each bot's `soul.md`.** Without it, a bot follows instructions but cannot
   make a judgement call in the owner's voice. The owner approves it before the
   bot sees it. Keep it to character; procedures go in the bot's `protocol.md`.
7. **Leads do not do the labour.** A lead that writes the code or the copy it is
   meant to review has stopped reviewing it.

## Writing a bot's profile

Keep it under 250 words, and answer, in this order:

1. What does it own?
2. What must it never do?
3. Whose voice does it write in?
4. Which surfaces does it touch?
5. What is the one thing it should escalate immediately?

Everything else — schedules, connectors, secrets — belongs in the bot's other files,
not in the profile.
