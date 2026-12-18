---
name: client-pulse
description: Weekly status for each active client — what was delivered, what's next, anything at risk — and the routine update email.
---

# client-pulse

Runs every {{schedule.weekly_review_day}}. Agency COO only.

1. For each active client in the spec's client list: what shipped this week (from repos,
   tasks, sent mail), what's next, anything overdue or at risk, invoice status.
2. Draft the routine weekly update email to the client's main contact.
3. Gate: if the spec has exception `send_to_customer: existing_client_routine_update`,
   send it; otherwise approval. Anything about price, scope change, a delay over a week,
   or money owed is **always** approval.
4. Owner gets one table: client, status (green/amber/red), the one thing to do.
5. A client showing signs of leaving is on the wake list.
