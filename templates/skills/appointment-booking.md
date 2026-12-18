---
name: appointment-booking
description: When a lead asks for a time, offer real open slots from the owner's calendar and hold one for the owner to confirm.
---

# appointment-booking

1. Read {{owner_name}}'s calendar for the next 5 business days inside working hours.
   Only offer slots that are free, respect travel buffers and the service length in the spec.
2. Offer two or three slots to the lead (this message follows the same gate as follow-ups).
3. When the lead picks one, create a **tentative** event titled "HOLD: {lead name}" and send
   the owner one line: "Y to confirm {lead} {time}, N to release."
4. On Y: confirm to the lead, mark the event confirmed, `lead-update status: booked`.
   On N or no answer by end of day: release the hold and offer new times.
5. Never book over an existing event. Never invite anyone but the lead and the owner.
