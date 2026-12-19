---
name: seo-blog
description: Weekly SEO/GEO blog draft for the business website, built from real questions leads asked.
---

# seo-blog

Runs every {{schedule.weekly_review_day}}.

1. Pull last week's lead questions from the lead inbox (`GET /leads?since=7d`) and the
   service list in the spec. Pick the one question most likely to be searched locally.
2. Draft 700–1,000 words: answer first, local proof (neighborhoods served), a short FAQ,
   one call to action. Plain language, owner's voice, no invented stats or reviews.
3. Add a title tag, meta description, and FAQ schema JSON-LD.
4. Gate: publishing is `publish_public`. Open a draft (PR or CMS draft) and send the owner
   the link to approve. Never publish directly.
