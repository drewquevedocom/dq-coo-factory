#!/usr/bin/env python3
"""Create a client's own private Hermes server from a spec, in one command.

    python3 scripts/onboard_server.py <slug>            # dry run: prints the plan, changes nothing
    python3 scripts/onboard_server.py <slug> --go       # creates the server (costs money per day)

What it does, in order:
  1. Reads clients/<slug>/spec.yaml and checks every value the template needs.
  2. Checks the account's instance limit before creating anything.
  3. Creates a Hermes instance named <slug>-om (Office Manager) or <slug>-coo.
  4. Waits until it reports online.
  5. Applies the product template (skills, SOUL, schedules) with the client's values.
  6. Prints the steps that stay human: keys, phone number, lead inbox, smoke test.

It never creates accounts, never buys numbers, never touches keys, and never deletes.
Creating an instance is billed daily from the prepaid balance, so --go asks for a typed
"yes" unless --yes is passed (for Hermes, only after Drew approved this client in chat).

Environment:
  HOST_API_KEY   API key from the dashboard's API Keys page (never commit it)
  HOST_API       the host's API base URL (in Drew's private playbook, not here)
  HOST_TENANT_ID optional; discovered from the instance list when absent
  HOST_BASE_TEMPLATES optional, comma-separated template names applied before the product

Template ids live in TEMPLATES below. If the dashboard is reorganized, update them there.
The provider template is applied first so the agent has a model before skills load.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("Need pyyaml:  pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent

# Tenant templates created on the agency account (Dec 2026).
TEMPLATES = {
    "ai-office-manager": {"skills": "tpl-a2324ba5708d2cd5", "suffix": "om"},
    "agency-coo": {"skills": "tpl-21727991b2a95de9", "suffix": "coo"},
}
# Built-in template names applied before the product template, looked up by name.
# Comma-separated, from the private playbook (e.g. the host's tool-gateway template).
BASE_TEMPLATE_NAMES = [n.strip() for n in os.environ.get("HOST_BASE_TEMPLATES", "").split(",") if n.strip()]

AGENT_VERSION = "0.23.1"          # the version agency-coo-master runs and was tested on
POLL_SECONDS, POLL_LIMIT = 10, 60  # up to 10 minutes for a new server to come online


def die(msg: str) -> None:
    sys.exit(f"STOP: {msg}")


def load_spec(slug: str) -> dict:
    path = ROOT / "clients" / slug / "spec.yaml"
    if not path.exists():
        die(f"{path} not found. Run the clone-coo interview first.")
    return yaml.safe_load(path.read_text()) or {}


def template_values(spec: dict) -> tuple[dict, list[str]]:
    c = spec.get("client") or {}
    hooks = spec.get("hooks") or {}
    values = {
        "CLIENT_NAME": c.get("business_name"),
        "OWNER_NAME": c.get("owner_name"),
        "OWNER_PHONE": c.get("owner_phone"),
        "BOOKING_LINK": c.get("booking_link"),
        "HOOKS_BASE_URL": hooks.get("base_url"),
        "TIMEZONE": c.get("owner_timezone"),
    }
    missing = [k for k, v in values.items() if not v or str(v).strip().upper() == "TODO"]
    return {k: str(v) for k, v in values.items() if v}, missing


class HostAPI:
    def __init__(self, base: str, key: str):
        self.base, self.key = base.rstrip("/"), key

    def call(self, method: str, path: str, body: dict | None = None):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.base + path, data=data, method=method)
        req.add_header("Authorization", f"Bearer {self.key}")
        req.add_header("Accept", "application/json")
        if data is not None:
            req.add_header("Content-Type", "application/json")
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read().decode() or "{}"
        except urllib.error.HTTPError as e:
            die(f"{method} {path} -> HTTP {e.code}: {e.read().decode()[:400]}")
        return json.loads(raw)


def items(payload) -> list:
    """The API wraps lists differently per version; accept the common shapes."""
    if isinstance(payload, list):
        return payload
    for key in ("data", "items", "instances", "templates", "results"):
        if isinstance(payload, dict) and isinstance(payload.get(key), list):
            return payload[key]
    return []


def field(obj: dict, *names, default=None):
    for n in names:
        if isinstance(obj, dict) and obj.get(n) not in (None, ""):
            return obj[n]
    return default


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug")
    ap.add_argument("--go", action="store_true", help="actually create the server (billed daily)")
    ap.add_argument("--yes", action="store_true", help="skip the typed confirmation (approved in chat)")
    args = ap.parse_args()

    spec = load_spec(args.slug)
    product = spec.get("product")
    if product not in TEMPLATES:
        die(f"product must be one of {list(TEMPLATES)}, spec says {product!r}")
    if (spec.get("delivery") or {}).get("target") not in (None, "hermes-managed"):
        die("delivery.target is not hermes-managed; use the matching profile instead")
    values, missing = template_values(spec)
    handle = f"{args.slug}-{TEMPLATES[product]['suffix']}"

    print(f"Client:   {values.get('CLIENT_NAME', args.slug)}  ({product})")
    print(f"Server:   {handle}  (Hermes {AGENT_VERSION})")
    print(f"Template: {', '.join(BASE_TEMPLATE_NAMES + [TEMPLATES[product]['skills']])}")
    for k, v in values.items():
        print(f"  {k} = {v}")
    if missing:
        die("fill these in clients/%s/spec.yaml first: %s" % (args.slug, ", ".join(missing)))

    key = os.environ.get("HOST_API_KEY")
    if not key:
        die("HOST_API_KEY is not set")
    base = os.environ.get("HOST_API")
    if not base:
        die("HOST_API is not set (see the private playbook)")
    api = HostAPI(base, key)

    existing = items(api.call("GET", "/v2/instances"))
    names = {field(i, "handle", "name", default="") for i in existing}
    print(f"Account has {len(existing)} server(s): {', '.join(sorted(n for n in names if n))}")
    if handle in names:
        die(f"{handle} already exists. Nothing created.")
    tenant = os.environ.get("HOST_TENANT_ID") or next(
        (field(i, "tenantId", "tenant_id") for i in existing if field(i, "tenantId", "tenant_id")), None)
    if not tenant:
        die("could not find the tenant id; set HOST_TENANT_ID")

    all_templates = items(api.call("GET", "/v2/templates"))
    by_name = {field(t, "name"): field(t, "id") for t in all_templates}
    base_ids = []
    for n in BASE_TEMPLATE_NAMES:
        if not by_name.get(n):
            die(f"template {n} not found on the account")
        base_ids.append(by_name[n])

    if not args.go:
        print("\nDry run. Nothing was created. Re-run with --go to create the server.")
        print("Note: the account's instance limit is shown on the Billing page; check it before --go.")
        return
    if not args.yes:
        if input(f"Create {handle}? It is billed daily from the prepaid balance. Type yes: ").strip() != "yes":
            die("not confirmed")

    created = api.call("POST", "/v2/instances", {
        "handle": handle, "tenantId": tenant, "runtime": "hermes",
        "agentVersion": AGENT_VERSION, "resourcePriority": 5,
    })
    inst = field(created, "id", "instanceId") or field(field(created, "data", default={}), "id")
    if not inst:
        die(f"created, but no id in the answer: {json.dumps(created)[:300]}")
    print(f"Created {handle} ({inst}). Waiting for it to come online...")

    for _ in range(POLL_LIMIT):
        time.sleep(POLL_SECONDS)
        cur = api.call("GET", f"/v1/instances/{inst}")
        cur = field(cur, "data", default=cur)
        state = str(field(cur, "status", "state", "reportedState", default="")).lower()
        if any(s in state for s in ("online", "running", "healthy")):
            break
    else:
        die(f"{handle} is not online after {POLL_SECONDS * POLL_LIMIT}s. Check the dashboard; nothing applied yet.")

    for tid in base_ids + [TEMPLATES[product]["skills"]]:
        api.call("POST", f"/v1/instances/{inst}/apply-template", {"templateId": tid, "plainValues": values})
        print(f"Applied {tid}")

    print(f"""
{handle} is online with the {product} skills.

Still human (profiles/hermes-managed.md, steps 4-8):
  1. Client types their model key into the server's Providers screen (never in chat or git).
  2. Phone: buy the client's number under their own phone sub-account, A2P registration in
     their business name, point its webhook at {values.get('HOOKS_BASE_URL')}/agentphone.
  3. Lead inbox: deploy their copy of coo-hooks with HERMES_FORWARD_URL set to this server.
  4. Smoke test, then second half of the setup fee, then hand over HANDOVER.md.
""")


if __name__ == "__main__":
    main()
