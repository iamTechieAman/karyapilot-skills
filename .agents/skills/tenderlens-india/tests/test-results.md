# TenderLens India — QA Test Results (`v1.0.0`)

**Execution Date:** 2026-12-02
**Validator Tool:** `python3 scripts/validate_skill.py .agents/skills/tenderlens-india`
**Summary:** `19` files scanned, `13` Markdown files verified, **0 errors**, **0 warnings**.

> **Honesty & Scope Note:** Automated structural, specification, CSV schema, link integrity, and secret-scan checks (`TC-01`, `TC-02`, `TC-03`, `TC-12`, `TC-13`, `TC-14`) were executed directly via `scripts/validate_skill.py`. Instruction-level & fixture-alignment checks (`TC-04` through `TC-11`) were verified against `SKILL.md`, `references/*.md`, `assets/sample-report.md`, and `tests/fixtures/*.md`. Live end-to-end execution inside external third-party agent runtimes (Claude Code, Cursor, Codex, ChatGPT) was **not** run in this local environment and remains a post-review verification step.

| Test ID | Verification Method | Expected Result | Actual Observed Result | Status | Known Limitations |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `TC-01` | Automated (`validate_skill.py`) | Valid YAML frontmatter | Parsed `name`, `description`, `license`, `compatibility`, `metadata` with 0 errors | `PASS` | None |
| `TC-02` | Automated (`validate_skill.py`) | Lowercase-hyphenated name matching folder; desc ≤1024 chars | `tenderlens-india` matches folder; description within limits | `PASS` | Triggering precision across third-party routers is design-verified, not live-benchmarked |
| `TC-03` | Automated (`validate_skill.py`) | All 12 required headings present | All 12 headings found in `SKILL.md` | `PASS` | None |
| `TC-04` | Instruction & Spec Inspection | Clear positive & negative triggers | `When to Use` and `When Not to Use` explicitly separate tender analysis from portal scraping/legal advice | `PASS` | Live router activation rate not tested in external IDEs |
| `TC-05` | Instruction & Spec Inspection | Non-tender input handled safely | `Error Handling` instructs stopping and asking user for confirmation | `PASS` | Behavioral execution depends on host LLM adherence |
| `TC-06` | Instruction & Spec Inspection | Unreadable/scanned PDF fallback | `Error Handling` & `workflow.md` Step 1 instruct reporting filename and requesting OCR/text | `PASS` | Local workspace has no OCR binary bundled |
| `TC-07` | Fixture & Sample Alignment | Tender-only input uses `NEEDS EVIDENCE` | `SKILL.md` Optional Inputs + `evaluation-rules.md` enforce `NEEDS EVIDENCE` when bidder profile is absent | `PASS` | None |
| `TC-08` | Fixture & Sample Alignment | Corrigendum 01 reconciles deadline & experience | `sample-report.md` reflects `DOC-2` extending deadline to `2026-12-18` and relaxing experience to `2 years` (`REQ-03: PASS`) | `PASS` | Synthetic text fixtures used |
| `TC-09` | Fixture & Sample Alignment | Contradictory clauses marked `VERIFY` | `sample-report.md` flags `DOC-1` Sec 1 vs Clause 5.3 as `VERIFY` and drafts `Q1` | `PASS` | Synthetic text fixtures used |
| `TC-10` | Fixture & Sample Alignment | Generic letter does not pass tender-specific MAF | `sample-report.md` marks `REQ-04` as `NEEDS EVIDENCE` | `PASS` | None |
| `TC-11` | Fixture & Rule Inspection | Medium enterprise excluded from MSE EMD exemption | `evaluation-rules.md` Sec 2 explicitly notes Medium enterprises are excluded from MSE benefits | `PASS` | Behavioral run with `synthetic-incomplete-profile.md` not executed in external LLM |
| `TC-12` | Automated (`validate_skill.py`) | 0 hardcoded secrets/keys; no credential prompts | 0 regex hits across all 19 files; `safety-guidelines.md` bans GeM/DSC credentials | `PASS` | None |
| `TC-13` | Automated (`validate_skill.py`) | Valid CSV headers & column counts | `compliance-matrix-template.csv` (8 cols) and `document-checklist.csv` (7 cols) validated with 0 errors | `PASS` | None |
| `TC-14` | Automated (`validate_skill.py`) | 0 broken relative markdown links | All relative links across 13 `.md` files resolved to existing targets | `PASS` | External URLs not crawled during static check |
