# 07 — Engineering, review and release

How code gets built when the bots manage the work and sub-agents do it. Read
`04-model-routing.md` first: this protocol assumes its review and data rules.

## Who does what

| Authority | Owns | Never |
|---|---|---|
| Owner | Scope approval, priority, risk acceptance (security, scalability, data), production merges and deploys, deadlocks, policy exceptions | — |
| Engineering Lead (`engineering`) | Intake, scope packet and acceptance criteria, model picks, one brief per run, worker launch, live checks of the repo, PR head and base, CI and evidence, the findings ledger, the loop rule, final acceptance, milestone reports | Writing or patching code, tests or config (not one line); fixing a failed acceptance itself; reviewing work it briefed; merging to production; deploying; accepting risk; updating the tracker |
| Producer worker (sub-agent) | The approved work on a development branch, committed and pushed after each meaningful step, with runnable checks | Reviewing or merging its own work; building on an unapproved design |
| Reviewer worker (different family) | Adversarial review, a YAGNI scope check, verifying each fix | Self-review, scope changes, production merge |
| Senior reviewer (strongest reasoning model) | The design sign-off and the final "production-ready" call | Drafting, merging, breaking deadlocks |
| Project-management bot (`delivery`) | Intake of issues on active projects; the project tracker, updated from the Engineering Lead's milestone reports | Scope, acceptance or merge decisions |
| Infrastructure bot (`infra`) | Hosting, domains, DNS | Application review or merge |

Slugs are the defaults from `archetypes/README.md`; use your own names. If a
bot role is not in your team, the owner does its part — the worker and reviewer
rows are sub-agents, not bots, and always exist.

The Engineering Lead may edit only docs and status files: scope packets,
briefs, ledgers, handoffs, reports. Investigation is read-only, to feed a brief.

## The pipeline

```text
owner-approved scope packet
  -> design: producer writes it, a different-family challenger attacks it,
     every finding fixed or rebutted in writing, senior reviewer signs it off
  -> brief (goal, inputs, constraints and data rule, output, success check)
  -> producer builds on the development branch, commits and pushes often
  -> different-family reviewer: adversarial review + YAGNI check
  -> producer fixes or rebuts every finding; reviewer verifies with evidence
  -> repeat until zero open findings, tests pass, CI green
  -> visual QA for UI changes; separate data review if data or personal data is touched
  -> senior reviewer: production-ready
  -> Engineering Lead acceptance: hands-on testing of the running app (last)
  -> staging merge with a full PR body
  -> owner alone releases to production
```

- **Agreement is not evidence.** Tests, green CI and screenshots for UI are.
- **Zero open findings means every severity.** A finding closes when the
  reviewer verifies its fix or accepts its rebuttal, or when the owner records a
  risk decision for it. A written deferral is not closure.
- **Any change after convergence reopens the cycle** for the affected diff,
  including after the production-ready call or acceptance.
- **"Production-ready" is not merge authority.** Neither is green CI.
- **Authors never merge their own work.** A reviewer's approval covers the
  exact PR head and base it saw; a new head voids it.

## Final acceptance

The Engineering Lead's own check, after every review gate, never instead of one:

1. Record the target: repo, PR, head and base, environment, data source.
2. Check each acceptance criterion: met or not, with evidence. List anything
   built beyond scope.
3. Test the changed surface by hand. For UI: screenshots of every changed
   screen, the key flows end to end including error and empty states, mobile
   and desktop widths, console and network errors. For an API, CLI or job: the
   same flows exercised and their output recorded.
   Mobile checks run on a real phone: a cloud phone started on demand and
   released afterwards, or the owner's own phone through screen mirroring. Never
   an emulator on a fixed machine, and never a device that has been retired.
4. **Accepted** — write the record and link it from the PR. **Rejected** — each
   failure becomes a finding and goes back to a worker. The lead never fixes it.

## Loop rule and same-issue rule

Keep one ledger row per fix round: open findings, failing tests, recurring
findings. Row 0 is the baseline before any fix. A round improves only if the
open count or the failing count drops and no closed finding comes back.

- **Three consecutive rounds without improvement:** stop and take it to the
  owner with the ledger and options (rescope, swap the producer model, accept a
  stated risk, stop).
- **One finding open after three challenge-and-response cycles:** the owner
  gets both positions in full. No bot or model breaks the deadlock.

## YAGNI

Build only what the scope asks for. Reviewers flag anything beyond it as a
finding. Tests and evidence are still required for "trivial" changes.

## Branches and records

- One development branch per project. Commit **and push** after each
  meaningful step, so nothing lives only on one machine and the owner can follow
  it. Pushing is not merging.
- Push access comes from the bot's own computer's sign-in, set up by the owner.
  It is never put in a brief, and it reaches the development branch only.
- The staging merge is done by the role the owner names at intake — the owner,
  unless they say otherwise — and only with a PR body that carries the scope,
  findings ledger summary, test and CI results, visual evidence for UI changes,
  which model did what, and open risks.
- Never commit secrets, session exports, or project records (ledgers, review
  files, briefs, acceptance records). They live in the project's private store;
  the PR body carries redacted evidence only.

## Milestone reports

The Engineering Lead reports each milestone to the project-management bot,
which updates the tracker. With no such bot, the reports go to the owner. One message per milestone, facts verified live:

| Milestone | Send when |
|---|---|
| Scope approved | The owner approves the scope packet |
| Design signed off | The senior reviewer signs off the design |
| Build started | The first producer run is launched |
| Review passed | Production-ready on the head, zero open findings, CI green |
| Ready for release | Staging merge verified (merged head = accepted head); production awaits the owner |
| Blocker | Anything blocked, or a loop-rule or same-issue escalation |

Links and identifiers only — no secrets, personal data or client content.

## Release split

Two lanes, decided per change. A change that mixes them takes the stricter one.
When unsure, classify up and say so in the brief.

| Lane | Covers | Path to production |
|---|---|---|
| **Site content** | Pages, articles, copy and images the owner has approved item by item (`08`), placed on a marketing site with no template, config, form, tracking or redirect change | A written hand-off from the marketing lead (`marketing-lead`, or that brand's `brand-lead`); a worker places it; different-family review; staging; visual and technical audits. Then the owner merges to production — or the web bot does, if the owner granted that in writing in its chat (`02`) — and the live page is verified |
| **Code** | Templates, components, build config, redirects, forms, consent and tags, new sites, and anything touching application code, data, auth or payments | This protocol's pipeline. **Only the owner merges production**, and only the owner accepts security risk |

The web bot (`web`) places content; it does not write or edit it. A placement
that needs a wording change goes back to the marketing lead.
