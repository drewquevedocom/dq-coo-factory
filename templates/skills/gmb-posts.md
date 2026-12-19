---
name: gmb-posts
description: Weekly Google Business Profile post drafts and a profile health check.
---

# gmb-posts

Runs every {{schedule.weekly_review_day}}.

1. Draft two posts for the week: one offer/service, one proof (finished job, tip).
   Under 300 characters each, one photo suggestion, one call-to-action button choice.
2. Check the profile for gaps the owner can fix: missing hours, categories, services,
   unanswered reviews, no photos in 30 days. List at most three.
3. Draft replies to new reviews (gate: `publish_public`, owner approves each).
4. Until API posting is set up, hand the owner the ready-to-paste post. Never post on
   their behalf without a yes.
