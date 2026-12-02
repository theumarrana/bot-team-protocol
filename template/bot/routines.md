# Routines — <Display name>

One block per routine. A routine with no failure path is not a routine, it is a hope.

## <Routine name>

- **Schedule:** <cron or natural language, and the timezone>
- **Trigger:** <schedule, event, or manual>
- **Writes:** <nothing / drafts / sends — if it writes, the owner approves it>
- **Delivery:** <where the output lands>
- **Failure alert:** <where a failure goes, and who reads it>
- **Kill switch:** <how to stop it without logging in at 03:00>
- **Idempotency:** <what happens if it runs twice>

**Prompt**

```text
<paste the prompt verbatim, not a description of it>
```

<!--
If the routine produces nothing new, it should say nothing rather than reporting
"no changes" every day. A daily ping with the same three items trains the reader to
ignore the alert that matters.
-->
