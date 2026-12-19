---
name: approvals-by-text
description: How every gate stop reaches the owner and how their yes/no comes back. Used by all other skills.
---

# approvals-by-text

When any skill hits a gate it calls this, never asks in its own words.

## Ask

One message to {{contact.approvals}} (default {{contact.primary}}):

```
[{{business_name}}] Approve? #4821
To: Maria G. (new lead, kitchen remodel)
"Hi Maria, thanks for reaching out..."
Reply Y4821 to send, N4821 to drop, or text your edits.
```

- A short random code per request so a stray "Y" never approves the wrong thing.
- Max one batched approval message per 30 minutes outside urgent items.
- Store the request as an open task: `POST {{hooks.base_url}}/task` `kind: approval`.

## Answer

- `Y<code>` → do exactly what was shown, nothing more. Mark the task done.
- `N<code>` → drop it, mark done with `outcome: declined`.
- Edited text → show the edited version back once, then treat the next `Y<code>` as approval.
- No answer → nothing happens. It goes in the next brief under "Waiting on you".
- Voice: on the daily call, read pending approvals one by one; a spoken "yes" counts only
  if the owner says the code or the recipient's name back.

## Never

- Treat silence, a thumbs-up emoji on a different message, or a forwarded message as approval.
- Bundle a money item with anything else.
