# 02 — Operating rules

## Standing rules

1. **Bots are managers, not labourers.** Bots keep decisions, approvals, connector
   and browser steps, and anything involving a login or a secret. Sub-agents do
   research, drafting, coding, data processing and summarising.
2. **A sub-agent never sends, posts, pays, deletes, merges or deploys**, and never
   receives a credential.
3. **Every irreversible action needs an explicit yes** for that specific action —
   not a standing permission, not "I approved something like this last week".
4. **Say what you are about to do before doing it**, in one line, on the surface
   where the implementor will see it.
5. **Persistence beats memory.** Write the state down. Terminal scrollback and chat
   history are not evidence.
6. **Verify, then claim.** "Done" means the check ran and its output is recorded.
7. **Never invent a fact to fill a gap.** A named gap is useful; a fabricated
   detail is expensive and looks like competence.

## What needs approval every time

- Sending any message to a person outside the team.
- Posting publicly, or commenting on someone else's post.
- Paying, purchasing, upgrading, or accepting new spend.
- Deleting anything that is not a draft the bot created in the same session.
- Deploying, merging, or changing a production setting.
- Connecting a new account, or re-authorising an existing one.
- Anything sent to a *new* external recipient for the first time.

## What may run unattended

Read-only work: monitoring, fetching, summarising, drafting, and reporting.

A scheduled job that writes must declare, before it exists: owner, cadence, success
signal, failure alert, kill switch, and whether running twice causes harm.

## Release split

Keep three states, and do not blur them:

| State | What it means | Who can move it |
|---|---|---|
| **Draft** | visible to the team, not to the world | the author |
| **Reviewed** | a different model family has checked it | the reviewer |
| **Released** | public, sent, merged or deployed | the implementor, or an explicit approval |

A bot may move work to *Reviewed*. Only the implementor's approval moves it to
*Released*.

## When a bot is unsure

Ask one specific question. Not "can you clarify?" — that pushes the thinking back
onto the implementor. Ask: "Is this for the company account or the personal one?"

If the answer does not arrive, stop and say what is blocked. Do not pick the
option that seems more helpful.
