# Intake — answer this first

Nothing is created, connected, scheduled or sent until these answers exist in
writing. Each section says why it is asked and what breaks if it is skipped.

Answer in a document you keep, not in chat: bots lose chat, and this becomes the
reference every later decision points at.

---

## 1. The company

1. What is the company called, and what does it sell, in one sentence a customer
   would recognise?
2. Who is the buyer — role, company size, and the situation that makes them look?
3. Which three competitors come up most often, and what does each claim?
4. What may a bot **never** say about the company or a competitor?
5. What proof exists that a bot may cite — case studies, numbers, testimonials —
   and where does it live?

*Why:* every bot writes in the company's voice. Without this, they write in a
generic voice that reads as marketing filler.

## 2. The personal brand

1. Does one exist, separate from the company? Under what name?
2. Which channels, and who else posts there?
3. Where is the line between the personal brand and the company brand? For each
   pair of brands: walled, per item, links only, or fully connected
   (`protocols/05-names-and-brands.md`)?
4. Is the owner employed elsewhere, or bound by any contract that limits what the
   personal brand may say about the company — for example, thought leadership
   only, never promotion or lead generation?
5. What topics are off limits, and what must never be commented on?
6. Who approves a personal post: the owner, always, or an editor?

*Why:* the most damaging failure in this kit is a bot that posts the company brand
on a personal account, or comments as the owner on a sensitive thread.

## 3. The team

1. Which bots do you want? The setup assistant first lists every role in
   `archetypes/README.md` with what it does, what it needs and what it depends
   on, then asks. Start with four or five, not twenty.
2. Any chosen bot that depends on, or reports to, a role you did not choose: add
   that role, or does the owner stand in for it?
3. Who reports to whom, and who coordinates — a coordinator bot, or the owner?
4. Which surfaces are shared between bots, and who owns each?
5. What is each bot in the final selection called — the default name, or your
   own? (Names are yours; roles come from the archetypes.)

The full procedure is *Importing only the bots you need* in
`archetypes/README.md`. Only the chosen bots are built, and every reporting line
and handoff in the team's files resolves to the owner or a built bot.

*Why:* two bots on one inbox or one social account is the most common operational
failure, and it cannot be fixed later without an incident.

## 4. Surfaces and accounts

For each surface — email, calendar, social, support, website, ads, analytics,
finance, repositories — list:

1. the account it uses,
2. which bot owns it,
3. whether the bot may read only, draft, or act,
4. who else has access.

*Why:* "could not be enumerated" is how account access is usually lost. Write it
down now, while you still know.

## 5. Data rules

1. Which data may never leave your control — client records, legal, financial,
   health, personal?
2. Which model providers may see it, and which may not?
3. What must be anonymised before it reaches a hosted model?

*Why:* a model routing table without a data rule will eventually send a client's
confidential file to the cheapest provider. Decide before, not after.

## 6. Approvals

1. Which actions need a yes every time: sending, posting, paying, deleting,
   deploying, contacting a customer?
2. Who gives that yes, and on which surface?
3. What may run unattended, and what is the worst thing an unattended run may do?
4. What are the quiet hours, if any?

*Why:* "ask when unsure" produces either paralysis or silent risk. An explicit list
produces neither.

## 7. Platforms and hosting

1. Where do the bots run?
2. Where do they talk to you — which chat platform, which channels, private or shared?
3. Is there a shared context store, and who may write to it?
4. Who is allowed to talk to the bots — a named allowlist, or anyone in the workspace?
5. Does each bot have its own computer for sub-agent runs, and may your local
   machine be used as the backup?
6. Where does each brand's work get stored: personal cloud storage for the
   personal brand, the company drive for company work, or something else?
7. How do you test on mobile: a cloud phone on demand, or your own phone through
   screen mirroring?

*Why:* an open workspace plus an approval-free bot is remote control for everyone
in it.

## 8. Review and quality

1. Which work must be reviewed before it is used, published or merged?
2. Which model families are available to you, and which may act as reviewer?
   Which model is senior enough to give the final sign-off on designs and code?
3. Who signs off work that goes to a customer?
4. Who merges code to production? (This kit's answer is the owner alone.) Does
   approved site content get a standing release path, or an approval each time?
5. Can sub-agents run headless on each bot's own computer (see §7)?

*Why:* the independence rule (reviewer from a different family than the author)
only works if you can name two families you actually have access to.

---

## When the answers are incomplete

Do not invent them. Mark the section open, do what does not depend on it, and ask
again. `protocols/01-intake-gate.md` says how to proceed without blocking
everything.
