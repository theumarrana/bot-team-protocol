# Template

Copy this once per bot you chose to import, not for the whole catalogue. One folder
per bot, five files, filled in this order. Use the bot's chosen name everywhere,
and point any reference to a bot you did not import at the owner or the bot that
covers it.

```bash
SLUG=your-chosen-slug
mkdir -p bots && mkdir "bots/$SLUG" && cp -r template/bot/* "bots/$SLUG/"
# the second mkdir fails if that bot already exists, so nothing is overwritten
```

| File | Fill it with | Wrong if |
|---|---|---|
| `profile.md` | What it owns, what it must never do, whose voice, which surfaces | It reads as a job description instead of a boundary |
| `soul.md` | How it thinks and sounds: judgement, refusals, what it escalates | It describes tasks instead of character |
| `connectors.md` | Which accounts, by name, and the access level | It contains a credential |
| `routines.md` | Each scheduled job: prompt, schedule, delivery, failure alert | It says "runs daily" without saying what happens when it fails |
| `settings.json` | The pinned model and non-secret settings | The model field is empty — it will then follow whatever the default is |

**Souls go to the owner first.** Draft `soul.md`, have the owner approve it, and
only then give it to the bot.

**Length caps.** If the platform caps the live profile field (check the current
limit; on Grok Bot it was 20,000 characters when this was written), keep `soul.md` as the full version in
the repository and paste a condensed `soul-live.md` that stays under the cap and
says where the full soul lives. Change the full one first, then re-condense.

Delete a file only if you can say why in the bot's profile. An unfilled file is
worse than a deleted one: it looks maintained.

**Order matters.** Profile before soul: you cannot write how a bot thinks until you
have written what it is allowed to do. Connectors before routines: a routine that
needs an account the bot does not have will fail silently at 06:00.

## The test

Hand the folder to someone who has never met your team and ask them to describe the
bot. If they get the role, the boundary and the voice right, it is written. If they
describe a helpful assistant, it is not.
