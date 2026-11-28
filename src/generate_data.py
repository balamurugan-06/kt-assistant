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


def write_json(data: list[dict], file_path: Path) -> None:
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def main() -> None:
    write_json(TEAM, RAW_DIR / "team.json")
    print(f"Wrote {len(TEAM)} team members")

    write_json(TICKETS, RAW_DIR / "jira_tickets.json")
    unique_ids = {ticket["ticket_id"] for ticket in TICKETS}
    print(f"Wrote {len(TICKETS)} tickets ({len(unique_ids)} unique IDs)")


if __name__ == "__main__":
    main()