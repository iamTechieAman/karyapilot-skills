---
name: tenderlens-india
description: Analyses Indian government tender documents (GeM, CPPP, PSU, State e-Procurement), extracts bidder eligibility, EMD, turnover, and technical requirements, compares corrigenda, and produces source-linked bid-readiness reports with PASS/FAIL/NEEDS EVIDENCE/VERIFY/NOT APPLICABLE statuses. Use when evaluating an Indian tender PDF/DOCX/text, checking MSME/Startup exemptions, building a compliance matrix, or drafting pre-bid clarification questions.
license: Proprietary (KaryaPilot Labs Commercial License)
compatibility: Specification-verified against the Agent Skills standard (Claude Code, Cursor, OpenAI Codex, ChatGPT) and live-tested in Google Antigravity. Requires host agent file/document reading capability for PDF/DOCX inputs (or pasted text fallback).
metadata:
  author: KaryaPilot Labs
  version: "1.0.0"
  category: business-automation
---

# TenderLens India — Government Tender Bid-Readiness Copilot

## Purpose

TenderLens India helps Indian MSMEs, GeM sellers, manufacturers, service providers, and tender consultants evaluate government and PSU tender documents accurately before committing bid effort. It extracts eligibility, financial, technical, EMD, and documentation requirements, reconciles corrigenda, maps company evidence clause-by-clause, flags commercial risks, and drafts pre-bid clarification questions—with every finding anchored to a source document, page number, and section/clause.

## When to Use

Activate this skill when the user asks to:
- Analyse an Indian government tender, RFP, NIT, GeM bid document, ATC (Additional Terms and Conditions), or BOQ specification.
- Check whether a company or MSME/Startup meets bidder eligibility, turnover, net worth, or past-experience criteria.
- Identify EMD (Earnest Money Deposit), tender fee, PBG (Performance Bank Guarantee), and exemption rules.
- Compare a base tender document against one or more corrigenda or pre-bid minutes.
- Generate a clause-wise compliance matrix, mandatory document checklist, commercial risk summary, or pre-bid clarification questions.

## When Not to Use

Do NOT use this skill to:
- Scrape, log into, or submit bids on live government portals (GeM, CPPP, eProcure, IREPS) or impersonate an official government service.
- Guarantee tender eligibility, L1 selection, or bid acceptance.
- Draft falsified certificates, fabricated work orders, or altered financial statements.
- Provide binding legal or chartered accountant sign-off (all outputs are structured decision-support, not legal advice).
- Analyse non-procurement general contracts (employment agreements, NDAs, consumer leases) unless explicitly adapted.

## Required Inputs

1. **Primary Tender Document(s)**: At least one tender file (PDF, DOCX, Markdown, or pasted text) containing NIT, eligibility/PQC, ATC, or technical specifications.

## Optional Inputs

1. **Corrigendum / Addendum / Pre-Bid Minutes**: One or more amendment files to supersede or clarify base tender clauses.
2. **Bidder / Company Profile**: Turnover (last 3–5 FYs), Udyam MSME / DPIIT Startup registration, GST/PAN status, OEM authorizations (MAF), past work orders/completion certificates, ISO/BIS certifications, and net worth/solvency data.
3. **Target Lot / Schedule**: Specific item, schedule, or BOQ line if the bidder is bidding selectively.

If Optional Inputs are missing, proceed with tender extraction and mark bidder-dependent checks as `NEEDS EVIDENCE` (never assume compliance).

## Workflow

Follow the full procedure in [references/workflow.md](references/workflow.md):

1. **Intake & Inventory**: List all provided files, document types (Base NIT, ATC, Corrigendum 1..N, Company Profile), and readability status. If PDF/DOCX parsing is unavailable, request extracted text or OCR output.
2. **Corrigendum Reconciliation**: Apply amendments chronologically to the base tender; log every superseded, added, or conflicting clause.
3. **Requirement Extraction**: Extract Bid Summary (ID, Authority, Portal, Dates, EMD, Tender Fee, PBG, Bid Validity), Eligibility/PQC, Financial Criteria, Technical/OEM Criteria, and Mandatory Documents.
4. **Evidence Mapping & Evaluation**: Compare each extracted requirement against the Bidder Profile using the deterministic rules in [references/evaluation-rules.md](references/evaluation-rules.md).
5. **Risk & Clarification Drafting**: Identify commercial/operational traps (liquidated damages, tight delivery SLAs, unilateral termination, payment milestones, jurisdiction) and draft polite, clause-referenced pre-bid clarification questions for ambiguous or contradictory terms.
6. **Report Assembly**: Output the structured report using [references/output-schema.md](references/output-schema.md) and populate [assets/compliance-matrix-template.csv](assets/compliance-matrix-template.csv) and [assets/document-checklist.csv](assets/document-checklist.csv) when CSV deliverables are requested.

## Analysis Rules

- **Strict Source Attribution**: Every finding MUST cite `Source Document`, `Page Number` (or `"Unpaginated / Text"` if plain text), `Section / Clause`, `Extracted Requirement`, `Supporting Evidence`, `Assessment`, and `Uncertainty / Missing Information`.
- **Allowed Assessment Statuses ONLY**:
  - `PASS` — Verified in provided bidder evidence and meets or exceeds requirement (including valid documented MSME/Startup exemption).
  - `FAIL` — Verified in provided bidder evidence and explicitly falls short of a mandatory requirement with no applicable exemption.
  - `NEEDS EVIDENCE` — Requirement is clear, but bidder profile/supporting document was not provided or lacks specific proof.
  - `VERIFY` — Clause is ambiguous, contradictory across documents/corrigenda, or requires buyer clarification / legal / CA verification.
  - `NOT APPLICABLE` — Clause applies only to a category, lot, or bidder type outside the current bid scope (state why).
- **No Guessing**: Never extrapolate missing turnover years, unverified work-order values, or implicit MSME exemptions (e.g., some tenders explicitly disallow MSE turnover/experience relaxation for critical/safety items).
- **Corrigendum Precedence**: Later dated corrigenda override earlier ones and the base tender. If two amendments conflict without clear precedence, mark `VERIFY`.

## Output Format

Follow [references/output-schema.md](references/output-schema.md) and [assets/sample-report.md](assets/sample-report.md). Every report must include:
1. Executive Bid-Readiness Summary (Overall Readiness: `GO` / `CONDITIONAL GO` / `NO-GO` / `INSUFFICIENT EVIDENCE`, with explicit disclaimer).
2. Tender Metadata & Key Dates / Financial Outlay (EMD, Tender Fee, PBG, MSME/Startup Exemption status).
3. Corrigendum Change Log (if corrigenda provided).
4. Clause-Wise Compliance Matrix (using the 5 allowed statuses).
5. Mandatory Document Checklist (mapped to Annexures/Formats).
6. Commercial & Delivery Risk Register.
7. Pre-Bid Clarification Questions (ready to copy-paste into GeM/CPPP representation).
8. Missing Evidence & Action Plan.

## Error Handling

- **Missing / Unreadable File**: Stop processing that file, state the exact filename and failure reason (e.g., scanned image-only PDF without OCR, password-protected PDF, unsupported binary), and request plain text or OCR-processed input.
- **No Bidder Profile Provided**: Complete full requirement extraction and checklist generation; assign `NEEDS EVIDENCE` to all bidder-specific clauses.
- **Contradictory Clauses**: Do not silently pick one interpretation. Quote both clauses with page/section citations, mark `VERIFY`, and generate a pre-bid clarification question.
- **Non-Tender Document**: Inform the user that the file does not appear to be a tender/RFP/NIT and ask for confirmation before proceeding.

## Security and Privacy

Follow [references/safety-guidelines.md](references/safety-guidelines.md):
- Treat all tender files, pricing sheets, turnover certificates, PAN/GST numbers, and bank details as confidential.
- This skill contains no hidden network calls or external servers of its own; however, document processing depends on the connected AI agent and its model provider's data-handling policies.
- Never embed user data into skill files/logs, and never request portal passwords, DSC (Digital Signature Certificate) PINs, or GeM login credentials.

## Limitations

- Cannot access live GeM, CPPP, or state procurement portals directly; relies solely on user-supplied documents unless the host environment explicitly provides an authorized integration.
- Scanned image-only PDFs require OCR or vision-capable document reading before accurate clause extraction.
- Does not replace qualified legal, tax/CA, or technical sign-off prior to bid submission.

## Examples

### Example 1: GeM Bid + Corrigendum + MSME Profile
**User**: "Check if our company (`msme-profile.md`) is eligible for `gem-cctv-bid.pdf` after `corrigendum-1.pdf`."
**Action**: Reads all three files, notes Corrigendum 1 reduced prior experience from 3 years to 2 years and clarified EMD exemption for Udyam Micro/Small enterprises, evaluates each clause, flags missing OEM MAF certificate as `NEEDS EVIDENCE`, and outputs the full source-linked report.

### Example 2: Tender PDF Only (No Company Profile)
**User**: "Extract all eligibility rules, EMD, and mandatory documents from `nit-solar-pump.pdf`."
**Action**: Extracts Bid Summary, PQC, technical specs, and document checklist; marks bidder-dependent compliance rows as `NEEDS EVIDENCE` and lists exact documents the MSME must gather.
