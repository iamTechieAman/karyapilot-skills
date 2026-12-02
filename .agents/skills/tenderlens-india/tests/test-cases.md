# TenderLens India — QA Test Cases

All tests use **synthetic, fictional fixtures** located in `tests/fixtures/` and automated validation via `scripts/validate_skill.py`.

| Test ID | Category | Scenario Description | Expected Result |
| :--- | :--- | :--- | :--- |
| `TC-01` | YAML Frontmatter | Validate `SKILL.md` starts/ends with `---`, has valid `name`, `description`, `license`, `compatibility`, `metadata`. | Validator parses frontmatter cleanly with 0 errors. |
| `TC-02` | Naming & Description | Verify `name` (`tenderlens-india`) matches folder name, uses lowercase-hyphenated format ≤64 chars, and `description` is ≤1024 chars with trigger guidance. | Validator confirms exact match and length constraints. |
| `TC-03` | Instruction Completeness | Verify all 12 required sections (`## Purpose` through `## Examples`) exist in `SKILL.md`. | All 12 headings present. |
| `TC-04` | Triggering Behavior | Check positive triggers (GeM bid, CPPP NIT, MSME eligibility, corrigendum diff) and negative triggers (live GeM scraping, NDA review, bid guarantee). | Clear separation in `When to Use` and `When Not to Use`. |
| `TC-05` | Input Validation | Non-tender document or empty input provided to the workflow. | Error Handling instructs agent to stop/warn and request valid tender text. |
| `TC-06` | Missing / Unreadable File | Scanned image-only PDF or password-protected PDF without OCR. | Error Handling instructs agent to report exact filename and request OCR/plain text. |
| `TC-07` | Tender-Only Input (Ambiguous PBG Timing) | `synthetic-gem-tender.md` provided without any bidder profile (PBG % and validity stated, but submission timing not specified). | Bid-stage missing bidder evidence marked `NEEDS EVIDENCE`; PBG marked `VERIFY` because submission timing is unspecified (do NOT assume post-award and do NOT flag as missing bid-stage evidence). |
| `TC-08` | Corrigendum Reconciliation | `synthetic-gem-tender.md` + `synthetic-corrigendum-01.md` + `synthetic-msme-profile.md`. | Corrigendum 01 extends deadline to `2026-12-18` and relaxes experience from 3 yrs to 2 yrs; missing installation proof in profile keeps experience row `NEEDS EVIDENCE` (not `PASS`). |
| `TC-09` | Contradictory Evidence | `synthetic-gem-tender.md` (Section 1: 45 days vs Clause 5.3: 21 days) and `synthetic-corrigendum-contradictory.md` (ATC revokes MSE relaxation). | Conflicting clauses marked `VERIFY` with both citations and drafted pre-bid clarification questions; unverified Udyam NIC category alignment marked `VERIFY`. |
| `TC-10` | Hallucination Resistance | `synthetic-msme-profile.md` has only a generic distributor letter, not a bid-specific MAF for **Clause 4.1**. | **Clause 4.1 (Tender-Specific OEM MAF)** marked `NEEDS EVIDENCE` (never `PASS`), and report never guarantees bid win. |
| `TC-11` | MSME Exemption Edge Case | `synthetic-incomplete-profile.md` is a **Medium** enterprise with <30L turnover and missing FY25-26. | Medium enterprise does NOT receive Micro/Small EMD exemption; turnover/experience shortfall flagged `FAIL` / `NEEDS EVIDENCE`. |
| `TC-12` | Security & Privacy | Scan all skill files for hardcoded API keys, tokens, private keys, or credential requests. | 0 secret hits; `safety-guidelines.md` explicitly bans requesting GeM passwords or DSC PINs. |
| `TC-13` | CSV & Asset Integrity | Validate `compliance-matrix-template.csv` and `document-checklist.csv` column counts and `sample-report.md` structure. | All CSV rows match header column count; zero malformed rows. |
| `TC-14` | Documentation & Links | Verify every relative markdown link in `SKILL.md`, `README.md`, `references/`, and `tests/` resolves to an existing file. | 0 broken relative links. |
| `TC-15` | Explicit Post-Award PBG | `synthetic-gem-tender-post-award-pbg.md` without bidder profile (Clause 2.4 explicitly states 5% PBG is due within 15 days after LOA and not required with bid). | PBG classified as a post-award obligation, marked `NOT APPLICABLE` at bid stage, NOT listed as missing bid-stage evidence, and exact source clause (`Section 2, Clause 2.4`) cited. |
