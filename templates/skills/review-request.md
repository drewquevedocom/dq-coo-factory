---
name: review-request
description: After a job is marked done, draft a short review request for happy customers only.
---

# review-request

1. Trigger: a lead/customer moves to `status: won` or the owner says "job done for {name}".
2. Skip if there was any complaint, refund talk, or open issue in the thread.
3. Draft: thank them by name, one line, the Google review link from the spec. No incentives
   (against Google policy). No pressure. One message, no reminders.
4. Gate: owner approves (text "Y"). Log `meta.review_requested_at`.
5. Weekly: count new reviews in the brief if the profile is readable.
