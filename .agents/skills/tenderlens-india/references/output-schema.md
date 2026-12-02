# TenderLens India — Output Schema

Every final TenderLens India report MUST follow this section order and field structure.

## 1. Header & Disclaimer
- **Product**: TenderLens India v1.0.0 (KaryaPilot Labs)
- **Analysis Date**: YYYY-MM-DD
- **Documents Analysed**: List of Document IDs, filenames, and readability notes.
- **Overall Bid-Readiness**: `GO` | `CONDITIONAL GO` | `NO-GO` | `INSUFFICIENT EVIDENCE`
- **Disclaimer**: State clearly that this is an automated decision-support analysis based solely on user-supplied documents, is not legal/CA advice, and does not guarantee eligibility or bid award.

## 2. Tender Snapshot & Financial Outlay
Markdown table with:
- Tender / Bid ID
- Issuing Authority & Portal
- Scope Summary & Estimated Value
- Key Dates (Publish, Pre-Bid, Clarification Cutoff, Bid Submission, Opening)
- Bid Validity (Days)
- Tender Fee, EMD Amount & Mode, PBG %
- MSE / Startup Exemption Status (with exact page/clause citation)

## 3. Corrigendum Change Log
(Include if corrigenda/addenda are provided; otherwise state `"No corrigenda provided."`)
Columns: `Corrigendum ID & Date | Target Clause / Page | Original Term | Amended Term | Impact (Relaxation / Tightening / Conflict)`

## 4. Clause-Wise Compliance Matrix
Every row MUST include all 8 fields:
`Req ID | Source Doc | Page | Section / Clause | Extracted Requirement | Supporting Evidence | Assessment | Uncertainty / Missing Info`

- `Assessment` must be one of: `PASS`, `FAIL`, `NEEDS EVIDENCE`, `VERIFY`, `NOT APPLICABLE`.

## 5. Mandatory Document & Annexure Checklist
Columns: `Item # | Document / Annexure Name | Source Citation | Applicability | Bidder Status (Ready / Missing / Needs CA-Notary / Verify) | Notes`

## 6. Commercial & Delivery Risk Register
Columns: `Risk ID | Source Citation | Risk Category (LD / Payment / SLA / Scope / Legal) | Severity (High / Medium / Low) | Clause Summary | Mitigation / Clarification Needed`

## 7. Pre-Bid Clarification Questions
Numbered list formatted for direct submission on GeM/CPPP:
- **Q#**: `[Source Doc, Page X, Clause Y]` — *Current Clause* → *Ambiguity / Issue* → *Requested Clarification*.

## 8. Action Plan & Next Steps
Prioritized checklist of actions (evidence to collect, CA/UDIN certificates to request, OEM MAF to obtain, clarifications to submit before cutoff).
