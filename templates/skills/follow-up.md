---
name: follow-up
description: Hourly sweep of leads that are due a follow-up. Drafts the next touch; stops after the configured number of tries.
---

# follow-up

Runs hourly between {{schedule.follow_up_window}} {{owner_timezone}}.

1. `GET {{hooks.base_url}}/followups-due` (Bearer `HOOK_SECRET`).
2. For each lead, write the next touch in {{owner_name}}'s voice: one or two sentences,
   references what they asked, one clear next step (book link or a yes/no question).
3. Gate: if the spec has `send_to_customer: follow_up` as an exception, send it; otherwise
   batch the drafts into one approval message (`approvals-by-text`), max 5 per batch.
4. After sending: `POST /lead-update` with `follow_up_count + 1`, next interval from
   `schedule.follow_up_intervals_hours` (default 24, 72, 168).
5. When the intervals run out, set `status: cold` and stop. Never a fourth chase.
6. Any reply from the lead pauses follow-ups for that lead and alerts the owner.
