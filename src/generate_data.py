import csv
import json
from pathlib import Path

import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"

TEAM = [
    {"username": "arjun.m",  "full_name": "Arjun Mehta",   "role": "Tech Lead",         "joined": "2023-01-09", "status": "active",  "last_day": None},
    {"username": "ravi.k",   "full_name": "Ravi Kumar",    "role": "Developer",         "joined": "2023-03-01", "status": "leaving", "last_day": "2026-12-31"},
    {"username": "priya.n",  "full_name": "Priya Nair",    "role": "Developer",         "joined": "2024-02-12", "status": "active",  "last_day": None},
    {"username": "anita.s",  "full_name": "Anita Sharma",  "role": "Developer",         "joined": "2023-05-15", "status": "left",    "last_day": "2026-06-30"},
    {"username": "kiran.p",  "full_name": "Kiran Patel",   "role": "Developer",         "joined": "2025-07-01", "status": "active",  "last_day": None},
    {"username": "sneha.r",  "full_name": "Sneha Reddy",   "role": "QA Engineer",       "joined": "2023-08-21", "status": "active",  "last_day": None},
    {"username": "vikram.j", "full_name": "Vikram Joshi",  "role": "QA Engineer",       "joined": "2024-10-07", "status": "active",  "last_day": None},
    {"username": "deepak.t", "full_name": "Deepak Thomas", "role": "DevOps Engineer",   "joined": "2023-02-01", "status": "active",  "last_day": None},
    {"username": "meera.v",  "full_name": "Meera Varma",   "role": "Support Engineer",  "joined": "2024-04-15", "status": "active",  "last_day": None},
    {"username": "mohan.r",  "full_name": "Mohan Rao",     "role": "Support Engineer",  "joined": "2023-06-05", "status": "left",    "last_day": "2026-08-15"},
]

# Defined separately because we deliberately put it in the ticket list twice
# (a planted duplicate, as if the Jira export glitched).
SYNC_FAILURE_TICKET = {
    "ticket_id": "OMS-147",
    "type": "Incident",
    "component": "Inventory",
    "priority": "High",
    "title": "Nightly inventory sync job failed",
    "description": "The nightly job that syncs stock levels from the warehouse API failed. Product pages showed wrong stock counts the next morning.",
    "reporter": "mohan.r",
    "assignee": "anita.s",
    "status": "Done",
    "created": "2026-05-18",
    "resolved": "2026-05-18",
    "resolution": "The warehouse API changed its date format from DD-MM-YYYY to YYYY-MM-DD. Updated the parser in inventory_sync.py to accept both formats. Re-ran the job manually with: python inventory_sync.py --date 2026-05-17",
    "linked_docs": ["Inventory Sync Job"],
    "comments": [],
}

TICKETS = [
    {
        "ticket_id": "OMS-101",
        "type": "Task",
        "component": "Orders",
        "priority": "High",
        "title": "Build order placement API",
        "description": "Create the POST /orders endpoint that validates cart items, checks stock and creates an order record.",
        "reporter": "arjun.m",
        "assignee": "anita.s",
        "status": "Done",
        "created": "2025-01-15",
        "resolved": "2025-02-10",
        "resolution": "Endpoint is live. Validation rules are documented in the wiki page Order Placement Flow.",
        "linked_docs": ["Order Placement Flow"],
        "comments": [],
    },
    {
        "ticket_id": "OMS-118",
        "type": "Task",
        "component": "Payments",
        "priority": "High",
        "title": "Integrate PayFlow payment gateway",
        "description": "Integrate the PayFlow gateway for card and UPI payments, including automatic retry when a payment attempt fails.",
        "reporter": "arjun.m",
        "assignee": "ravi.k",
        "status": "Done",
        "created": "2025-03-03",
        "resolved": "2025-04-20",
        "resolution": "Integration complete. Failed payments are retried 3 times with a 5 second gap. Gateway timeout is set to 10 seconds. See wiki page Payment Integration.",
        "linked_docs": ["Payment Integration"],
        "comments": [],
    },
    {
        "ticket_id": "OMS-125",
        "type": "Bug",
        "component": "Inventory",
        "priority": "Medium",
        "title": "Stock count goes negative after cancelled orders",
        "description": "QA found that cancelling an order did not return reserved stock, so stock counts drifted below zero.",
        "reporter": "sneha.r",
        "assignee": "anita.s",
        "status": "Done",
        "created": "2025-06-02",
        "resolved": "2025-06-09",
        "resolution": "Cancelled orders were not releasing reserved stock. Added a release step to the nightly inventory sync job in inventory_sync.py.",
        "linked_docs": ["Inventory Sync Job"],
        "comments": [],
    },
    {
        "ticket_id": "OMS-131",
        "type": "Task",
        "component": "Deployment",
        "priority": "Medium",
        "title": "Automate UAT deployment",
        "description": "Manual UAT deployments take 2 hours and often miss steps. Automate them with a script.",
        "reporter": "arjun.m",
        "assignee": "deepak.t",
        "status": "Done",
        "created": "2025-08-11",
        "resolved": "2025-08-29",
        "resolution": "UAT is now deployed with deploy.sh using the --env uat flag. You must be connected to the office VPN. Full steps are in the runbook UAT Deployment.",
        "linked_docs": ["UAT Deployment"],
        "comments": [],
    },
    {
        "ticket_id": "OMS-137",
        "type": "Bug",
        "component": "Delivery",
        "priority": "High",
        "title": "Delivery status not updating for ShipFast courier",
        "description": "Orders shipped with the ShipFast courier stayed in 'Shipped' status even after delivery.",
        "reporter": "meera.v",
        "assignee": "priya.n",
        "status": "Done",
        "created": "2025-11-05",
        "resolved": "2025-11-14",
        "resolution": "The courier webhook signature check failed because the shared secret had expired. Rotated the secret and added an alert when webhook failures exceed 5 per hour.",
        "linked_docs": [],
        "comments": [],
    },
    {
        "ticket_id": "OMS-142",
        "type": "Incident",
        "component": "Payments",
        "priority": "Critical",
        "title": "Payment timeouts during festive sale",
        "description": "Customers saw 'payment failed' errors during the festive sale. Logs show PayFlow gateway responses taking 12 to 18 seconds.",
        "reporter": "meera.v",
        "assignee": "ravi.k",
        "status": "Done",
        "created": "2026-03-04",
        "resolved": "2026-03-05",
        "resolution": "Increased the gateway timeout from 10 seconds to 30 seconds in config/payment.yaml. The wiki page Payment Integration has not been updated yet.",
        "linked_docs": ["Payment Integration"],
        "comments": [
            {"author": "meera.v", "date": "2026-03-04", "text": "Over 300 failed payments in 2 hours. Escalating to Critical."},
            {"author": "ravi.k",  "date": "2026-03-05", "text": "Gateway is slow under heavy load. Raising the timeout as a hotfix. Long-term fix is asynchronous payment confirmation."},
        ],
    },
    SYNC_FAILURE_TICKET,
    SYNC_FAILURE_TICKET,  # planted duplicate, same record exported twice
    {
        "ticket_id": "OMS-153",
        "type": "Bug",
        "component": "Payments",
        "priority": "High",
        "title": "Refunds not reflected for UPI payments",
        "description": "Customers who paid by UPI did not see refunds in the order history, although money was returned.",
        "reporter": "vikram.j",
        "assignee": "ravi.k",
        "status": "Done",
        "created": "2026-07-21",
        "resolved": "2026-07-30",
        "resolution": "The refund webhook from PayFlow was ignored for the UPI payment type. Added UPI handling in refund_handler.py.",
        "linked_docs": [],
        "comments": [
            {"author": "arjun.m", "date": "2026-07-30", "text": "Ravi, please document how PayFlow webhooks work before your notice period ends."},
        ],
    },
    {
        "ticket_id": "OMS-158",
        "type": "Task",
        "component": "Orders",
        "priority": "Low",
        "title": "Add cancellation reason field",
        "description": "Store why a customer cancelled an order so the business can analyse cancellations.",
        "reporter": "arjun.m",
        "assignee": "kiran.p",
        "status": "In Progress",
        "created": "2026-09-02",
        "resolved": None,
        "resolution": None,
        "linked_docs": [],
        "comments": [],
    },
    {
        "ticket_id": "OMS-160",
        "type": "Incident",
        "component": "Deployment",
        "priority": "Medium",
        "title": "UAT deployment fails with permission denied",
        "description": "A new developer could not deploy to UAT. deploy.sh stopped with 'permission denied'.",
        "reporter": "kiran.p",
        "assignee": "deepak.t",
        "status": "Done",
        "created": "2026-10-14",
        "resolved": "2026-10-14",
        "resolution": "New joiners were not in the deploy-uat access group. Added kiran.p. New joiners must request deploy-uat access from DevOps before their first deployment.",
        "linked_docs": ["UAT Deployment"],
        "comments": [],
    },
]

WIKI_PAGES = [
    {
        "filename": "order-placement-flow.md",
        "title": "Order Placement Flow",
        "author": "anita.s",
        "last_updated": "2025-02-12",
        "body": """
# Order Placement Flow

## Overview
When a customer clicks "Place Order", the website calls the POST /orders endpoint.

## Validation rules
1. The cart must not be empty.
2. Each item quantity must be between 1 and 10.
3. Stock is reserved for 15 minutes while the customer completes payment.

## After payment
If payment succeeds, the order moves to CONFIRMED. If payment fails, the stock reservation is released after 15 minutes.

## Order statuses
PLACED -> CONFIRMED -> SHIPPED -> DELIVERED. An order can be CANCELLED only before it is SHIPPED.
""",
    },
    {
        "filename": "payment-integration.md",
        "title": "Payment Integration",
        "author": "ravi.k",
        "last_updated": "2025-04-22",
        "body": """
# Payment Integration

## Gateway
We use the PayFlow gateway for card and UPI payments. Gateway credentials are stored in the secrets vault under payflow/prod. Never put them in code.

## Timeout and retries
The gateway timeout is 10 seconds. Failed payments are retried 3 times with a 5 second gap between attempts.

## Webhooks
PayFlow sends a webhook when a payment succeeds, fails or is refunded. Details to be added.
""",
    },
    {
        "filename": "inventory-sync-job.md",
        "title": "Inventory Sync Job",
        "author": "anita.s",
        "last_updated": "2025-06-10",
        "body": """
# Inventory Sync Job

## What it does
The job runs every night at 01:00 IST. It pulls stock levels from the warehouse API and updates the products table.

## Releasing reserved stock
Since ticket OMS-125, the job also releases stock that was reserved by cancelled orders.

## Running it manually
Run: python inventory_sync.py --date YYYY-MM-DD

## If it fails
Check the log file logs/inventory_sync.log. Most failures are caused by changes in the warehouse API.
""",
    },
    {
        "filename": "new-joiner-guide.md",
        "title": "New Joiner Guide",
        "author": "arjun.m",
        "last_updated": "2025-09-01",
        "body": """
# New Joiner Guide

## First week checklist
1. Collect your laptop and VPN access from IT.
2. Read these wiki pages: Order Placement Flow, Payment Integration, Inventory Sync Job.
3. Ask your buddy to walk you through a UAT deployment.

## Who to ask
- Payments: ravi.k
- Inventory: anita.s
- Deployments: deepak.t
- Production support: mohan.r
""",
    },
    {
        "filename": "delivery-partners.md",
        "title": "Delivery Partners",
        "author": "priya.n",
        "last_updated": "2025-11-20",
        "body": """
# Delivery Partners

TODO
""",
    },
]

COMMITS = [
    {"commit_id": "c01a7e2", "author": "anita.s",  "date": "2025-01-20", "files_changed": "orders/api.py;orders/validation.py",    "message": "OMS-101 Add POST /orders endpoint"},
    {"commit_id": "c02b3f1", "author": "anita.s",  "date": "2025-02-07", "files_changed": "orders/validation.py",                  "message": "OMS-101 Add item quantity limits"},
    {"commit_id": "c03d8a4", "author": "ravi.k",   "date": "2025-03-18", "files_changed": "payment/gateway.py;config/payment.yaml", "message": "OMS-118 Integrate PayFlow gateway"},
    {"commit_id": "c04e1b9", "author": "ravi.k",   "date": "2025-04-15", "files_changed": "payment/retry.py",                      "message": "OMS-118 Add retry logic for failed payments"},
    {"commit_id": "c05f6c2", "author": "anita.s",  "date": "2025-06-06", "files_changed": "inventory/inventory_sync.py",           "message": "OMS-125 Release reserved stock for cancelled orders"},
    {"commit_id": "c06a2d7", "author": "deepak.t", "date": "2025-08-20", "files_changed": "scripts/deploy.sh",                     "message": "OMS-131 Automate UAT deployment"},
    {"commit_id": "c07b9e3", "author": "priya.n",  "date": "2025-11-12", "files_changed": "delivery/webhooks.py",                  "message": "OMS-137 Fix ShipFast webhook signature check"},
    {"commit_id": "c08c4f8", "author": "priya.n",  "date": "2025-11-13", "files_changed": "monitoring/alerts.py",                  "message": "OMS-137 Alert when webhook failures exceed 5 per hour"},
    {"commit_id": "c09d5a1", "author": "ravi.k",   "date": "2026-03-05", "files_changed": "config/payment.yaml",                   "message": "OMS-142 Increase gateway timeout from 10s to 30s"},
    {"commit_id": "c10e7b6", "author": "anita.s",  "date": "2026-05-18", "files_changed": "inventory/inventory_sync.py",           "message": "OMS-147 Accept both date formats from warehouse API"},
    {"commit_id": "c11f3c2", "author": "kiran.p",  "date": "2026-06-02", "files_changed": "README.md",                             "message": "fix typo"},
    {"commit_id": "c12a8d4", "author": "ravi.k",   "date": "2026-07-29", "files_changed": "payment/refund_handler.py",             "message": "OMS-153 Handle UPI refund webhooks"},
    {"commit_id": "c13b1e5", "author": "kiran.p",  "date": "2026-09-10", "files_changed": "orders/models.py",                      "message": "OMS-158 WIP add cancellation_reason column"},
    {"commit_id": "c14c6f9", "author": "deepak.t", "date": "2026-10-14", "files_changed": "scripts/deploy.sh",                     "message": "OMS-160 Show clear error when deploy-uat access is missing"},
]

MEETING_NOTES = [
    {
        "filename": "2026-06-25_kt-inventory_anita.txt",
        "text": """
kt session - inventory  (anita -> priya)
date: 25 jun 2026

- sync job runs nightly 01:00 IST, pulls stock from warehouse api
- if it fails check logs/inventory_sync.log first
- warehouse api changed date format once (see OMS-147), parser accepts both now
- to rerun for a missed day: python inventory_sync.py --date YYYY-MM-DD
- reserved stock for cancelled orders released in same job (OMS-125)
- pls ask deepak for server access, i couldnt add you

ran out of time, didnt cover the warehouse api auth setup.
mail me if stuck: anita.sharma@nimbustech.example
""",
    },
    {
        "filename": "2026-08-10_support-handover_mohan.txt",
        "text": """
support handover - mohan to meera
10 aug 2026

P1 incidents:
- payments failing -> check payflow status page first, then our logs. if its our side ask ravi (only one who knows the payment code)
- stock counts wrong -> almost always the nightly sync failed, rerun it (see inventory wiki)
- delivery status stuck -> courier webhook secret may have expired (happened w/ shipfast, OMS-137)

client contact at urbancart ops: suresh, +91 91234 56789, suresh.ops@urbancart.example
only call suresh for P1, for everything else raise in the shared jira board

tip: during sale days keep the payflow dashboard open, timeouts show there before customers complain

my number if something is really urgent: 98765 43210
""",
    },
    {
        "filename": "2026-11-20_kt-payments_ravi.txt",
        "text": """
KT payments - session 1
presenter: ravi | attendees: priya, kiran, arjun (joined late)

timeout + retries
- gateway timeout is 30s now (changed in OMS-142, config/payment.yaml). wiki still says 10s, need to update
- 3 retries, 5s gap

webhooks
- payflow posts to /webhooks/payflow for success, failure and refund
- we verify the signature using the secret in vault at payflow/webhook-secret
- UPI refunds come with a diffrent payment_type field, handled seperately in refund_handler.py (OMS-153)
- if a webhook is missed the order stays PENDING, can replay it from the payflow dashboard

session 2 (reconciliation job) - not done yet, need to schedule before dec 31
the nightly reconciliation job matches our payments with payflow settlement report. nobody else has run it.

questions after kt -> ravi.kumar@nimbustech.example or whatsapp 99887 76655
""",
    },
]

RUNBOOKS = [
    {
        "filename": "uat-deployment.md",
        "title": "UAT Deployment",
        "author": "deepak.t",
        "last_updated": "2025-08-30",
        "body": """
# UAT Deployment

## Before you start
1. Connect to the office VPN.
2. Pull the latest code: git pull origin main

## Deploy
3. Run: ./scripts/deploy.sh --env uat
4. The script takes about 10 minutes. Do not close the terminal.

## Verify
5. Open https://uat.urbancart.example/health and check it shows status OK.
6. Place one test order using the test card in the secrets vault under payflow/test-card.

## Rollback
If the health check fails, run: ./scripts/deploy.sh --env uat --rollback
""",
    },
    {
        "filename": "payment-incident-response.md",
        "title": "Payment Incident Response",
        "author": "mohan.r",
        "last_updated": "2026-04-02",
        "body": """
# Payment Incident Response

## When to use this
Use this runbook when customers report payment failures or the payment failure alert fires.

## Steps
1. Check the PayFlow status page. If PayFlow reports an outage, inform the client and wait.
2. Check logs/payment.log for timeout or signature errors.
3. Since OMS-142 the gateway timeout is 30 seconds. If responses are slower than that, the gateway is overloaded.
4. If more than 100 payments fail in one hour, raise a P1 incident in Jira.

## Escalation
Escalate to ravi.k for anything related to the payment code.
""",
    },
    {
        "filename": "production-deployment.md",
        "title": "Production Deployment",
        "author": "deepak.t",
        "last_updated": "2026-01-15",
        "body": """
# Production Deployment

## Rules
- Production deployments happen only on Tuesday or Thursday after 22:00 IST.
- Every deployment needs written approval from the UrbanCart change board.

## Deploy
1. Confirm the same build passed UAT.
2. Run: ./scripts/deploy.sh --env prod
3. Watch the payment and order dashboards for 30 minutes.

## Rollback
TBD
""",
    },
]

def write_json(data: list[dict], file_path: Path) -> None:
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def write_markdown_pages(pages: list[dict], folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    for page in pages:
        front_matter = (
            "---\n"
            f"title: {page['title']}\n"
            f"author: {page['author']}\n"
            f"last_updated: {page['last_updated']}\n"
            "---\n\n"
        )
        content = front_matter + page["body"].strip() + "\n"
        file_path = folder / page["filename"]
        file_path.write_text(content, encoding="utf-8")

def write_csv(rows: list[dict], file_path: Path) -> None:
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with open(file_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

def write_text_files(files: list[dict], folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    for item in files:
        file_path = folder / item["filename"]
        file_path.write_text(item["text"].strip() + "\n", encoding="utf-8")

def main() -> None:
    write_json(TEAM, RAW_DIR / "team.json")
    print(f"Wrote {len(TEAM)} team members")

    write_json(TICKETS, RAW_DIR / "jira_tickets.json")
    unique_ids = {ticket["ticket_id"] for ticket in TICKETS}
    print(f"Wrote {len(TICKETS)} tickets ({len(unique_ids)} unique IDs)")

    write_markdown_pages(WIKI_PAGES, RAW_DIR / "wiki")
    print(f"Wrote {len(WIKI_PAGES)} wiki pages")

    write_csv(COMMITS, RAW_DIR / "git_commits.csv")
    print(f"Wrote {len(COMMITS)} commits")

    write_text_files(MEETING_NOTES, RAW_DIR / "meeting_notes")
    print(f"Wrote {len(MEETING_NOTES)} meeting notes")

    write_markdown_pages(RUNBOOKS, RAW_DIR / "runbooks")
    print(f"Wrote {len(RUNBOOKS)} runbooks")


if __name__ == "__main__":
    main()