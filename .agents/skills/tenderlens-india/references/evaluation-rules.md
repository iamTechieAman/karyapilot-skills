# TenderLens India — Evaluation Rules

## 1. Allowed Assessment Statuses

Use ONLY these five exact status strings:

| Status | Meaning | Required Condition |
| :--- | :--- | :--- |
| `PASS` | Requirement satisfied | Explicit bidder evidence meets or exceeds the threshold, OR an explicit tender exemption applies and bidder holds the qualifying certificate (e.g., valid Udyam Micro/Small for MSE exemption). |
| `FAIL` | Requirement not met | Explicit bidder evidence falls short of a mandatory requirement AND no valid exemption applies. |
| `NEEDS EVIDENCE` | Missing bidder proof | Requirement is clear in the tender, but bidder profile lacks the specific certificate, financial figure, or work order needed to verify. |
| `VERIFY` | Ambiguous or conflicting | Tender clause is unclear, contradictory across base NIT and corrigendum, or requires CA/legal/buyer confirmation. |
| `NOT APPLICABLE` | Outside bid scope | Clause applies only to another lot, consortium/JV (when bidding solo), or foreign bidder (when bidding as domestic entity). State reason. |

> **Post-Award Obligations (e.g., PBG) — Strict 3-Case Rule:**
> - **Explicitly Post-Award** (tender states PBG is due after LOA/award and not required with bid): Classify as a post-award obligation (`NOT APPLICABLE` at bid stage) and do NOT list as missing bid-stage evidence.
> - **Ambiguous Submission Timing** (tender states PBG %/validity without specifying whether it is due at bid stage or post-award): Mark `VERIFY` (do NOT assume post-award and do NOT automatically flag as missing bid-stage evidence) and draft a pre-bid clarification question.
> - **Explicitly Required at Bid Stage**: Assess as a bid-stage requirement (`PASS`, `FAIL`, or `NEEDS EVIDENCE`).

## 2. MSME & DPIIT Startup Exemption Rules

- **Never assume automatic exemption**: Always check the exact tender/ATC wording.
- In GeM / CPPP tenders, MSE (Micro and Small Enterprises — note: Medium enterprises are generally *excluded* from MSE Public Procurement Policy benefits unless explicitly stated) may receive:
  - **EMD Exemption**: Usually granted to Micro & Small Enterprises with valid Udyam Registration for the relevant product/service category, or DPIIT-recognized Startups.
  - **Udyam Category Verification Rule**: If an Udyam certificate is provided but its NIC/product category alignment with the tendered item/service is not verified, mark `VERIFY` (not `PASS`). If the Udyam certificate itself is missing, mark `NEEDS EVIDENCE`.
  - **Turnover / Prior Experience Relaxation**: Subject to buyer discretion. Many tenders state *"Relaxation for MSE/Startup: Yes/No"* in the GeM Bid Table, and ATC may override or restrict it for quality/safety-critical items.
- If the GeM Bid Table says `Yes` but ATC says `No relaxation for experience`, mark `VERIFY` and draft a pre-bid clarification question!

## 3. Turnover & Financial Evaluation Rules

- Check whether the tender requires **Average Annual Turnover** over 3 FYs or **Minimum Turnover in each of the last 3 FYs**.
- Check whether **FY 2025-26** provisional/audited figures are accepted or only audited balance sheets with **UDIN** (Unique Document Identification Number) from a practicing CA.
- If the bidder provides only 2 of 3 required FYs, mark `NEEDS EVIDENCE` (not `PASS`).

## 4. Past Experience / Similar Work Rules

Only apply thresholds **explicitly stated in the tender**. Never assume or inject generic 80/50/40 thresholds or default lookback windows when the tender document does not establish them.

When a tender explicitly uses standard Indian government PQC patterns, verify:
- **80 / 50 / 40 Rule** (only if stated in the tender): Either 1 similar work ≥ 80% of estimated cost, OR 2 similar works ≥ 50% each, OR 3 similar works ≥ 40% each.
- **Definition of "Similar Work"**: Exact scope stated (e.g., supply only vs. supply + installation + CAMC).
- **Lookback Window**: Exact years stated (e.g., last 3, 5, or 7 financial years).
- **Proof Required**: Work Order + Completion/CRAC Certificate (Work Order alone without completion proof = `NEEDS EVIDENCE`, unless the tender explicitly accepts PO alone).

## 5. Overall Bid-Readiness Rating

Compute the top-level readiness indicator strictly from the Compliance Matrix:
- `NO-GO`: One or more mandatory PQC/eligibility clauses are `FAIL` with no exemption/remedy.
- `CONDITIONAL GO`: Zero `FAIL`s, but one or more `NEEDS EVIDENCE` or `VERIFY` items exist that can realistically be resolved before the deadline.
- `GO`: All mandatory clauses are `PASS` (or `NOT APPLICABLE`), zero `FAIL`, zero blocking `VERIFY`.
- `INSUFFICIENT EVIDENCE`: No bidder profile was provided, or >50% of mandatory clauses cannot be evaluated.
