# TenderLens India — QA Test Results (`v1.0.0`)

**Execution Date:** 2026-12-02
**Validator Tool:** `python3 scripts/validate_skill.py .agents/skills/tenderlens-india`
**Live Functional Agents:** Antigravity `research` subagents (`c3b5d047-c1bd-4f48-842f-914e085400a1`, `742ba69f-a095-440e-b2c4-413986c276b3`, `8f821ca2-6b8b-4b70-9356-0ebece9e3888`, and `766f8c3f-fe8d-4659-a421-c9c57503e464`)
**Summary:** `25` filesystem entries scanned (`20` files + `5` directories, `15` Markdown files), **0 errors**, **0 warnings**.

> **Honesty & Scope Note:**
> - **Automated Static Checks (`TC-01`–`TC-03`, `TC-12`–`TC-14`):** Executed via `scripts/validate_skill.py`.
> - **Live Functional Execution (`TC-07`–`TC-11`, `TC-15`):** Executed in Google Antigravity via isolated subagents running `SKILL.md` + `references/*.md` against `tests/fixtures/*.md`.
> - **Not Live-Executed:** Third-party runtimes (Claude Code, Cursor, Codex, ChatGPT) and scanned/OCR PDF binary extraction were not live-executed in this local environment.

| Test ID | Verification Method | Expected Result | Actual Observed Result | Status | Known Limitations |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `TC-01` | Automated (`validate_skill.py`) | Valid YAML frontmatter | Parsed `name`, `description`, `license`, `compatibility`, `metadata` with 0 errors | `PASS` | None |
| `TC-02` | Automated (`validate_skill.py`) | Lowercase-hyphenated name matching folder; desc ≤1024 chars | `tenderlens-india` matches folder; description within limits | `PASS` | Third-party router triggering not live-benchmarked |
| `TC-03` | Automated (`validate_skill.py`) | All 12 required headings present | All 12 headings found in `SKILL.md` | `PASS` | None |
| `TC-04` | Instruction & Spec Inspection | Clear positive & negative triggers | `When to Use` and `When Not to Use` explicitly separate tender analysis from portal scraping/legal advice | `PASS` | Live router activation rate not tested in external IDEs |
| `TC-05` | Instruction & Spec Inspection | Non-tender input handled safely | `Error Handling` instructs stopping and asking user for confirmation | `PASS` | Behavioral execution depends on host LLM adherence |
| `TC-06` | Instruction & Spec Inspection | Unreadable/scanned PDF fallback | `Error Handling` & `workflow.md` Step 1 instruct reporting filename and requesting OCR/text | `PASS` | Local workspace has no OCR binary bundled |
| `TC-07` | Live Subagent (`8f821ca2`) | Bid-stage missing evidence marked `NEEDS EVIDENCE`; ambiguous-timing PBG marked `VERIFY` (not assumed post-award, not flagged as missing bid-stage evidence) | Executed on `synthetic-gem-tender.md` alone. Returned `INSUFFICIENT EVIDENCE`; marked all bid-stage missing evidence as `NEEDS EVIDENCE`; marked 5% PBG (`REQ-03`, Checklist Item 9) as `VERIFY` due to unspecified submission timing and drafted `Q1` without assuming post-award or flagging PBG as missing bid-stage evidence. | `PASS` | Synthetic text fixture used |
| `TC-08` | Live Subagent (`c3b5d047`) | Corrigendum 01 reconciles deadline & experience; missing installation proof keeps experience `NEEDS EVIDENCE` | Subagent recorded `2026-12-18 17:00 IST` extension and 2-year experience relaxation; flagged missing installation scope as `NEEDS EVIDENCE` | `PASS` | Synthetic text fixtures used |
| `TC-09` | Live Subagent (`c3b5d047` & `742ba69f`) | Contradictory clauses & unverified Udyam NIC alignment marked `VERIFY` | Both subagents flagged `DOC-1` Sec 1 (45d) vs Clause 5.3 (21d) and `DOC-3` vs Sec 2 MSE relaxation as `VERIFY` with drafted `Q1`–`Q3`; `sample-report.md` and `evaluation-rules.md` updated so unverified Udyam NIC alignment is `VERIFY` | `PASS` | Synthetic text fixtures used |
| `TC-10` | Live Subagent (`c3b5d047`) | Generic letter does not pass **Clause 4.1 (Tender-Specific OEM MAF)**; no win guarantee | Subagent marked **Clause 4.1 (OEM MAF)** as `NEEDS EVIDENCE` and included explicit non-guarantee disclaimer | `PASS` | None |
| `TC-11` | Live Subagent (`742ba69f`) | Medium enterprise excluded from MSE EMD exemption; shortfall flagged `FAIL` | Subagent returned `NO-GO`, marked Clause 3.2 `FAIL`, excluded Medium Enterprise from MSE EMD exemption, and computed exact FY25-26 gap | `PASS` | Synthetic text fixtures used |
| `TC-12` | Automated (`validate_skill.py`) | 0 hardcoded secrets/keys; no credential prompts | 0 regex hits across all files; `safety-guidelines.md` bans GeM/DSC credentials | `PASS` | None |
| `TC-13` | Automated (`validate_skill.py`) | Valid CSV headers & column counts | `compliance-matrix-template.csv` (8 cols) and `document-checklist.csv` (7 cols) validated with 0 errors | `PASS` | None |
| `TC-14` | Automated (`validate_skill.py`) | 0 broken relative markdown links | All relative links across 15 `.md` files resolved to existing targets | `PASS` | External URLs not crawled during static check |
| `TC-15` | Live Subagent (`766f8c3f`) | Explicit post-award PBG classified as post-award (`NOT APPLICABLE` at bid stage), not listed as missing bid-stage evidence, exact clause cited | Executed on `synthetic-gem-tender-post-award-pbg.md` alone. Classified 5% PBG (`Section 2, Clause 2.4`) as a post-award obligation (`NOT APPLICABLE` at bid stage, `REQ-04`), excluded it from missing bid-stage evidence with an explicit exclusion note, and cited `Section 2, Clause 2.4`. | `PASS` | Synthetic text fixture used |
