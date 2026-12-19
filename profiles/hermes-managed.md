# Profile: hermes-managed

The client gets their own private Hermes server, cloned from the master snapshot.
This is the default for the AI Office Manager and Agency COO.

> Client-facing wording: "your own private server". Never name the hosting provider in
> anything the client sees. The provider and account details live in Drew's private
> playbook, not in this public repo.

## Before the clone
- First half of the setup fee received.
- `clients/<slug>/spec.yaml` written and `python3 scripts/generate.py <slug>` exits 0
  (or every remaining TODO/warning is accepted in writing).
- Client has created their own accounts: phone number provider (A2P registration in their
  business name), email/calendar access grant, model API key. We never create these.

## One command for steps 1-3

```bash
export HOST_API_KEY=...        # from the host dashboard, never committed
python3 scripts/onboard_server.py <slug>        # dry run: checks the spec and the account
python3 scripts/onboard_server.py <slug> --go   # creates <slug>-om / <slug>-coo and applies the product template
```

The script creates the server from the product template (skills, SOUL, schedules with the
client's name, owner, phone, booking link, hooks URL and timezone filled in), waits for it
to come online, and prints steps 4-8. It never touches keys, numbers or money beyond the
server's daily cost. The account has an instance limit: check it before `--go`.

## Steps by hand (about 60–90 minutes)
1. **Snapshot** the master instance (`agency-coo-master`) after a clean smoke test.
   Strip it: no Drew keys, no Drew memory, no Drew sessions. Use the "clean template"
   snapshot, never Drew's live one.
2. **New instance** from that snapshot, named `<slug>-om` (Office Manager) or `<slug>-coo`.
3. **Load the build:** copy `clients/<slug>/build/identity.md`, `skills/`, `schedules.yaml`
   into the instance's Hermes profile folder.
4. **Keys:** the client (or Drew on a screen-share with the client typing) pastes their keys
   into the host's Providers/Secrets screen. Nothing goes in chat, git or email.
5. **Lead inbox:** deploy the client's own copy of `coo-hooks` (new D1, new HOOK_SECRET,
   their domain `hooks.<client-domain>`), set `HERMES_FORWARD_URL` to the new instance.
6. **Phone:** point the client's number webhook at `https://hooks.<client-domain>/agentphone`.
7. **Smoke test:** one form lead → auto reply within 60s → row in D1; one missed call →
   text-back; one follow-up draft hits `approvals-by-text` and STOPS; one brief.
8. **Go-live:** second half of the fee, hand over `HANDOVER.md`, add the instance to Drew's
   Hermes Desktop as a remote so he can see it.

## Turning a client off
Pause the instance, then disable the client's Worker route. Keep their D1 export for 30 days.
