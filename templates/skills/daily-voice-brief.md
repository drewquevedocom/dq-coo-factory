---
name: daily-voice-brief
description: If the daily brief hasn't been read by the call time, phone the owner and read it, then take approvals by voice.
---

# daily-voice-brief

Runs at {{schedule.daily_call_time}} {{owner_timezone}} on working days.

1. Check whether today's `daily-brief` was opened/acknowledged. If yes, do nothing.
2. Otherwise call {{owner_name}} on the owner phone number in the spec (never a customer number).
3. Script, under 90 seconds:
   - "Good morning {{owner_name}}, it's your office manager. Three things."
   - Money line, today's top item, the count waiting on approval.
   - Read each pending approval; accept only per `approvals-by-text` voice rules.
4. If no answer: one text with the brief link, no second call.
5. Never call during quiet hours ({{schedule.quiet_hours}}).
