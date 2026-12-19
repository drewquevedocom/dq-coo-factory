# New client: from first call to live system

Who does what. "Auto" means it runs without anyone touching it; "Gate" means it stops for
Drew's yes; "Client" means only the client can do it (their account, their card, their ID).

```mermaid
flowchart TD
  A[Prospect calls or texts Deb, fills a site form, or books a call] -->|Auto| B[Lead saved in the lead inbox, Deb replies in seconds]
  B -->|Auto| C[Miles schedules follow-ups and texts Drew a summary]
  C --> D[15-minute call with Drew]
  D -->|Drew| E[Deposit: half the setup]
  E -->|Auto| F[Miles runs the clone-coo interview and writes clients/slug/spec.yaml]
  F -->|Gate| G[Drew approves the plan]
  G -->|Auto| H[onboard_server.py creates the client's private server and applies the product template]
  H -->|Client| I[Client adds their AI key, phone number registration, email and calendar access]
  I -->|Auto| J[Their own lead inbox deployed, phone webhook pointed at it]
  J -->|Auto| K[Smoke test: form lead, missed-call text-back, approval by text, daily brief]
  K -->|Drew| L[Go-live, second half of setup, handover]
  L -->|Auto| M[Client added to Drew's dashboard; daily report starts]
```

| Step | Who | Time | Notes |
|---|---|---|---|
| Lead captured and answered | Auto (Deb) | seconds | Demo line and site forms feed the same inbox |
| Follow-ups and owner summary | Auto (Miles) | hourly / daily | Drafts only unless a gate exception exists |
| Discovery call, deposit | Drew | 15 min | Stripe/Authorize.net link, Drew sends |
| Interview and spec | Auto (Miles, clone-coo) | 20 min | Unknowns stay TODO, never guessed |
| Approve plan | Gate (Drew) | 1 min | Script dry run shows exactly what will be created |
| Create private server + template | Auto (script) | ~10 min | Billed daily; account instance limit applies |
| Keys, number registration, email access | Client | 30 min | Never in chat, git or email |
| Lead inbox + phone webhook | Auto / Drew | 15 min | One copy of coo-hooks per client |
| Smoke test | Auto | 10 min | Must pass before go-live |
| Go-live, handover | Drew | 15 min | HANDOVER.md |

## What still blocks full automation

1. **Instance limit on the hosting account.** Ask the host to raise it before signing more
   than one client.
2. **Phone numbers per client.** Buying a number and carrier registration need the client's
   business details and a payment, so they stay a gated step (a phone sub-account per client
   keeps billing and opt-outs separate).
3. **Lead inbox per client.** Deploying a client's coo-hooks copy needs a Cloudflare deploy
   token on the master server; until one exists, Drew runs `npx wrangler deploy` once per client.
