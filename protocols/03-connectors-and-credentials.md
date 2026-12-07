# 03 — Connectors and credentials

## The model

| Thing | Where it lives | What may be written down |
|---|---|---|
| Which account a bot uses | `bots/<slug>/connectors.md` | account **names** only |
| The credential itself | the platform's own secret store, or the host environment | nothing, ever |
| Who may re-authorise | the implementor, in person | — |

## Rules

1. **Never store a password, token, key, OTP, recovery code or session cookie** in
   a repository, a prompt, a document, a task or a chat.
2. **Never paste a secret into a bot to "test" it.** If a connector needs a login,
   the implementor signs in.
3. **One owner per shared surface.** Two bots on one inbox, calendar or social
   account is the most common operational failure in a bot team.
4. **Least access.** Read-only unless the work needs a write. Draft-only unless the
   work needs a send.
5. **Revocable.** Every credential must be removable without breaking the person's
   own account. A bot must never hold the recovery path for a human's account.
6. **Reconnect deliberately.** When an account breaks, re-authorise it by name, one
   at a time, with the implementor present.

## Shared and bot-level settings

Many platforms let the owner set connectors, vault items and skills once for all
bots, and again per bot.

- **Bot-level settings only add.** A bot-level connector, vault item or skill sits
  on top of the shared ones. Do not switch a shared one off to scope a single bot;
  that removes it from every bot.
- **Not every connector has a bot-level option.** Some are shared or nothing.
  Record which ones, and scope those by the bot's `connectors.md` and its rules.
- **Move bot-specific items down.** A skill or vault item only one bot uses belongs
  at that bot's level, not in the shared set every bot loads. Plan the move, one
  bot at a time.

## Connector inventory (fill this in)

| Surface | Account | Owner bot | Access | Others with access |
|---|---|---|---|---|
| Email — work | | | read / draft / send | |
| Email — personal | | | read / draft / send | |
| Calendar | | | read / write | |
| Social — company | | | read / post | |
| Social — personal | | | read / post | |
| Support inbox | | | read / draft | |
| Website / hosting | | | deploy | |
| Analytics | | | read | |
| Ads | | | read / spend | |
| Repositories | | | read / write | |
| Finance | | | read | |

An empty cell is a decision not yet made. Fill it during intake, not during an
incident.

## When a connector fails

1. Name the failure and the surface, in one line.
2. State what is blocked because of it.
3. Do not substitute a different account "just to get it done".
4. Ask the implementor to reconnect — and say which account, exactly.

## Data-locality rule

Some data must not leave the organisation's control. Write the rule during intake
as a list: *this data may go to these providers; this data may go to no one.*

Then enforce it in model routing, not in good intentions. A routing table without a
data rule will send a confidential file to the cheapest provider the first time a
bot is in a hurry.
