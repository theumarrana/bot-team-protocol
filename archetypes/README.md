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
| `web` | **Web & SEO** | Site code, publishing, releases, on-site SEO | Domains or DNS (that is Ops); writing or editing copy (it places approved content); merging code changes to production | Owner |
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
   bot sees it.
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
