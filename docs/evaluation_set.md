# KT Assistant: Evaluation Set (answer key)

## Questions with known answers
| # | Question | Expected answer | Key sources |
|---|---|---|---|
| 1 | What is the payment gateway timeout? | 30 seconds. Wiki page is outdated (says 10s) | OMS-142, commit c09d5a1, KT notes (Ravi) |
| 2 | How do I deploy to UAT? | VPN, deploy.sh --env uat, verify /health. New joiners need deploy-uat access first | Runbook UAT Deployment, OMS-160 |
| 3 | How do I rerun the inventory sync for a missed day? | python inventory_sync.py --date YYYY-MM-DD | Wiki Inventory Sync Job, OMS-147, KT notes (Anita) |
| 4 | Why might delivery status stop updating? | Courier webhook secret expired | OMS-137, support handover (Mohan) |
| 5 | How do PayFlow webhooks work? | Posted to /webhooks/payflow, signature checked with vault secret payflow/webhook-secret | KT notes (Ravi) only |

## Question with NO answer (must say "not found")
| 6 | How do I restore the database from backup? | Not documented anywhere |

## Knowledge-risk findings expected
- Payments: only ravi.k (leaving 2026-12-31). HIGH risk
- Inventory: only anita.s (left 2026-06-30). Knowledge already orphaned
- Payment reconciliation job: known only to ravi.k, undocumented

## Data-quality issues expected
- Duplicate ticket: OMS-147 appears twice
- Ticket with no resolution: OMS-158
- Commit with no ticket ID: c11f3c2
- Near-empty page: Delivery Partners ("TODO")
- Placeholder section: Production Deployment rollback ("TBD")
- PII to mask: 3 phone numbers, 3 emails (meeting notes)
- Stale contacts: New Joiner Guide lists anita.s and mohan.r