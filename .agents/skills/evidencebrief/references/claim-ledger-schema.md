# Claim Ledger Schema

Use one row per atomic claim.

| Field | Meaning |
|---|---|
| `claim_id` | Stable ID, e.g. CL-001 |
| `claim` | Exact concise statement being checked |
| `claim_type` | Descriptive / Quantitative / Causal / Forecast / Interpretive |
| `status` | SUPPORTED / PARTIALLY SUPPORTED / CONTRADICTED / UNVERIFIED / STALE / NOT APPLICABLE |
| `confidence` | HIGH / MEDIUM / LOW / UNASSESSED |
| `scope` | Geography, population, product/version, and period |
| `supporting_sources` | Source IDs and exact passages / page / table / section |
| `counter_sources` | Evidence that conflicts or limits the claim |
| `date_basis` | Publication, event, effective and access dates |
| `limitations` | Method, coverage, assumptions, missing evidence |
| `next_action` | Verification needed or no further action |

## Example

| claim_id | claim | status | confidence | supporting_sources | limitations |
|---|---|---|---|---|---|
| CL-001 | A named survey reported a stated percentage of respondents identifying governance as a challenge. | SUPPORTED | MEDIUM | SRC-001, exact survey page | Vendor/consultancy survey; applies to surveyed respondents, not all organizations |

This example demonstrates the schema only. Replace it with evidence gathered for the actual task.
