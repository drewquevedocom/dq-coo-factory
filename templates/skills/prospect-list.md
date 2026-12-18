---
name: prospect-list
description: Weekly list of local businesses that fit the ideal customer, with a drafted first touch for each. Never sends cold outreach on its own.
---

# prospect-list

Runs every {{schedule.weekly_review_day}}.

1. Ideal customer from the spec (`ideal_customer`): area, industries, signs of budget
   (running ads, 20+ reviews, real website).
2. Find up to 15 businesses from public sources. Record where each fact came from.
3. For each: one-line reason it fits, the visible gap (slow replies, no follow-up, weak
   profile), and a drafted first touch for door-to-door or email.
4. Output a table to the owner. Cold outreach is always gated; no bulk sends, ever.
