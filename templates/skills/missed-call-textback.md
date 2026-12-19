---
name: missed-call-textback
description: When a call to the business number is missed, text the caller back within a minute from the approved template.
---

# missed-call-textback

Fires on a `call_ended` event with no answer / voicemail from the phone provider.

1. Skip if the caller opted out, is in the owner's personal contacts list, or was texted
   by this skill in the last 24 hours.
2. Send the approved text-back template (gate exception `send_to_customer: missed_call_textback`
   must be in the spec; otherwise draft for approval):
   "Sorry we missed you at {{business_name}}. How can we help? You can also book here: {booking_link}. Reply STOP to opt out."
3. Save the caller as a lead (`source: missed-call`) and hand the conversation to `speed-to-lead`
   rules for anything they reply.
4. If a voicemail transcript exists, put the one-line gist in the owner's next update.
