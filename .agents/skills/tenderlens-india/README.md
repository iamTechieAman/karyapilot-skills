# TenderLens India

**Government Tender Bid-Readiness Copilot** — by **KaryaPilot Labs**

TenderLens India is a portable, evidence-grounded AI Agent Skill for Indian MSMEs, GeM sellers, manufacturers, service providers, and tender consultants. It analyses tender documents, reconciles corrigenda, evaluates bidder eligibility against strict deterministic rules, flags commercial risks, and drafts pre-bid clarification questions.

## Key Features

- **Source-Linked Extraction**: Every requirement cites source document, page number, and section/clause.
- **5-Status Compliance Matrix**: `PASS`, `FAIL`, `NEEDS EVIDENCE`, `VERIFY`, `NOT APPLICABLE` — zero guesswork.
- **Corrigendum Reconciliation**: Chronologically tracks amendments and flags contradictions.
- **MSME & Startup Aware**: Checks Udyam / DPIIT Startup exemptions carefully (never assuming exemption where the tender restricts it).
- **Ready-to-Use Templates**: Includes CSV templates for compliance matrices and document checklists, plus a complete sample report.
- **Privacy-First**: Operates locally on user-provided files; never requires GeM/CPPP credentials or portal scraping.

## Package Contents

- `SKILL.md` — Core skill instructions and Agent Skills specification metadata.
- `references/workflow.md` — Detailed 6-step execution workflow.
- `references/evaluation-rules.md` — Deterministic status assignment and MSME/turnover/experience rules.
- `references/output-schema.md` — Standard report structure and table schemas.
- `references/safety-guidelines.md` — Confidentiality, compliance, and anti-hallucination guardrails.
- `assets/compliance-matrix-template.csv` — Reusable CSV compliance matrix.
- `assets/document-checklist.csv` — Reusable CSV document checklist.
- `assets/sample-report.md` — Example output report on a synthetic GeM tender.
- `tests/` — 12+ QA test scenarios, synthetic fixtures, and verification results.

## Compatibility

Works with any AI agent supporting the Agent Skills open specification (`SKILL.md`), including Google Antigravity, Claude Code, Cursor, OpenAI Codex, and ChatGPT. For binary PDF/DOCX files, ensure your agent has document/PDF reading tools enabled (or paste extracted text).

## Version

`1.0.0` (2026-12-02)
