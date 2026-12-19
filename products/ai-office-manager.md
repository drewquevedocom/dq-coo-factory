# Product: AI Office Manager

**Customer-facing name.** "Chatbots wait. This one follows up." Not a chatbot, an AI employee.

**Buyer:** an established local business (San Fernando Valley first) that already spends on
marketing and loses leads because nobody answers fast or follows up.

**Price:** $3,000 setup, half before the clone, half at go-live. Free website included.
Monthly running costs are the client's own (model usage, phone number, messaging).

**Promise in one line:** every new lead gets a reply in under a minute, a follow-up until
they book or say no, and the owner gets one short brief a day.

## Jobs (skills)

| Job | Skill | Runs | Default gate |
|---|---|---|---|
| Answer a new lead in seconds | `speed-to-lead` | On every new lead | **Auto** (approved template only) |
| Text back a missed call | `missed-call-textback` | On every missed call | **Auto** (approved template only) |
| Follow up until booked or "no" | `follow-up` | Hourly sweep | Draft + approve (owner can loosen) |
| Book the appointment | `appointment-booking` | When a lead asks for a time | Holds a slot, owner confirms |
| Ask happy customers for a review | `review-request` | After a job is marked done | Draft + approve |
| Owner's daily brief | `daily-brief` | Daily at brief time | Read-only |
| Approve from a text | `approvals-by-text` | Whenever a gate is hit | n/a |

## Tools it needs (per client, client's own accounts)

| Need | Default | Notes |
|---|---|---|
| Brain | Hermes on the client's own server | "Each client gets their own server" |
| Lead inbox | Client's own copy of the `coo-hooks` Worker + D1 | Website form, SMS, calls all land here |
| Phone/SMS | AgentPhone number (A2P registered) | STOP/HELP handled in the Worker |
| Email | Client's Gmail or M365 | Read + draft; sends only past a gate |
| Calendar | Google or Outlook | For booking |
| Owner channel | SMS or Telegram | Approvals and the brief |

## Approval rules (the five gates stay on)

1. **Auto-allowed, recorded as gate exceptions in the spec:** first reply to a brand-new
   lead and the missed-call text-back, *only* from templates the owner approved at setup,
   and never after STOP.
2. **Everything else that reaches a customer waits for the owner's yes** (text "Y 4821").
3. **Never:** quote a price that isn't in the price sheet, promise a date not on the
   calendar, spend money, publish, delete, or change settings.
4. Silence is not approval. Unanswered approvals roll into the next brief.

## What we say at the sale (and what we don't)

- Say: own server, own phone number, replies in under a minute, owner approves anything
  that isn't a first hello.
- Don't say the hosting provider's name. Don't promise it "closes deals"; it books and
  follows up.
