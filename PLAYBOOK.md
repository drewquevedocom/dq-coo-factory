# Clone-a-client playbook (short form)

The full version, with account-specific steps, lives in Drew's private playbook doc.
Nothing in this public repo names the hosting provider or holds a key.

| # | Step | Who | Done when |
|---|---|---|---|
| 1 | Discovery call; pick product (`ai-office-manager` / `agency-coo`) | Drew | Product chosen |
| 2 | First 50% of setup fee | Client | Paid |
| 3 | Hermes: "clone my system for <client>" → interview → `clients/<slug>/spec.yaml` | Drew + Hermes | Spec written |
| 4 | Owner approves reply templates (new lead, missed call, follow-ups) and gate exceptions | Client | Recorded in spec with name + date |
| 5 | `python3 scripts/generate.py <slug>` | Drew | Exit 0, or remaining items accepted in writing |
| 6 | Client creates their own accounts: phone number (A2P in their business name), model API key, email/calendar grant | Client | Accounts exist |
| 7 | New private server from the **clean** master snapshot; load `build/` | Drew | Instance up |
| 8 | Client's own `coo-hooks` Worker + D1 + `hooks.<their-domain>`; migrations applied | Drew | `/health` ok |
| 9 | Keys pasted by the client into the server's secrets screen | Client | No key ever in chat/git/email |
| 10 | Smoke test: form lead → reply < 60s; missed call → text-back; follow-up stops at approval; brief arrives | Drew | All four pass |
| 11 | Go-live: second 50%, HANDOVER.md, free website handed over | Drew + client | Paid |
| 12 | Add the instance to Drew's Hermes Desktop as a remote | Drew | Visible on PC |

Never: create accounts for the client, type the client's keys, turn a gate off without it
written in the spec, or name the hosting provider in client material.
