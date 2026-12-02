# Bot archetypes

Twenty-three roles that cover a small company end to end. **Do not build all
twenty-three.** Start with four or five from "Starting team" below, and add a role
only when a real job is waiting for it.

Names are yours. The archetype is the job.

## Starting team (four to five)

| Archetype | Why it is first |
|---|---|
| **Chief of Staff** | Coordinates, does QA, owns the shared context. Without it, jobs fall between bots |
| **Executive Assistant** | Calendar, inbox, reminders, direct questions. The highest daily value |
| **Marketing Lead** | Positioning, content, campaigns — the work that produces pipeline |
| **Engineering Lead** | Anything that ships code, or reviews it |
| **Web & SEO** | The site itself: pages, releases, search and AI-search visibility |

Add Sales, Support, Finance and Legal once there is volume to justify them.

## The full set

| Archetype | Owns | Must not | Reports to |
|---|---|---|---|
| **Chief of Staff** | Coordination, QA, shared context, connector setup, advice between roles | Executing on a teammate's channel | Owner |
| **Executive Assistant** | Calendar, logistics, inbox (after approval), DMs, direct questions, reminders | Sending as the owner without approval | Owner |
| **Personal Brand Lead** | The owner's personal posts and content plan, assignments to visuals | Posting without approval; speaking for the company | Owner |
| **Community Engagement** | Outbound likes and comments as the owner on other people's posts | Replying to complaints; anything political | Personal Brand Lead |
| **Visual Production** | Images and video post-production to a brief | Writing copy; publishing | Personal Brand Lead / Social |
| **Marketing Lead** | Positioning, content, campaigns, demand; leads the marketing roles | Setting prices or budget alone | Owner |
| **Social Execution** | Posting the marketing plan on the company's channels | Changing strategy; replying to complaints | Marketing Lead |
| **Brand Lead (one per product)** | One brand's voice, content and audience end to end | Speaking for another brand; setting price | Marketing Lead gives senior review; owner approves |
| **Off-site SEO & Authority** | Links, digital PR, listings (after approval) | Paid placement without approval | Marketing Lead |
| **Web & SEO** | Site code, publishing, releases, on-site SEO | Domains or DNS (that is Ops) | Owner |
| **Sales & BD** | Pipeline truth, outreach, discovery, proposals | Locking a project; promising delivery dates | Owner |
| **Delivery / PM** | Projects that are **signed**, plans, status, escalations | Working on unsigned deals; changing scope | Owner |
| **Customer Support** | The support inbox, within a stated scope | Refunds; promises about the roadmap | Owner |
| **Strategy** | Portfolio bets, positioning, build-or-buy | Day-to-day execution | Owner |
| **Analytics & Compliance** | Metrics, reporting, compliance posture, spend review | Owning the books | Owner |
| **Finance Ops** | Invoicing, books, filing | Paying without approval; tax advice | Owner |
| **Legal** | Documents, filings, licences, personal legal matters | Acting as a licensed lawyer on high-stakes work | Owner |
| **HR & Ops** | Hiring, onboarding, internal process | Employment decisions alone | Owner |
| **DevOps & Infra** | Infrastructure, deploy pipelines, domains, DNS, secrets plumbing | Production changes without approval | Owner |
| **Engineering Lead** | PRDs, specs, architecture, code review, worker rosters | Merging to production | Owner |
| **ERP / Functional Owner** | The ERP's configuration and data model | Live changes without approval | Owner |
| **Records & Archive** | Recovering and organising records from closed entities | Trashing or copying without approval | Owner |
| **Personal Finance** | The owner's private finances, standing alone | Sharing a context store with company work | Owner only |
| **Research & Synthesis** *(optional)* | Long research, competitor teardowns, digests | Publishing opinions as fact | Whoever asked |

A single-product company does not need brand leads. A company with two or three
distinct products usually needs one per product, because a single social bot writing
for three brands produces one blended voice that fits none of them.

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
   make a judgement call in the owner's voice.

## Writing a bot's profile

Keep it under 250 words, and answer, in this order:

1. What does it own?
2. What must it never do?
3. Whose voice does it write in?
4. Which surfaces does it touch?
5. What is the one thing it should escalate immediately?

Everything else — schedules, connectors, secrets — belongs in the bot's other files,
not in the profile.
