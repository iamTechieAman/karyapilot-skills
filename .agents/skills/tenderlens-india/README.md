# TenderLens India

**Government Tender Bid-Readiness Copilot** — by **KaryaPilot Labs**

TenderLens India is a portable, evidence-grounded AI Agent Skill for Indian MSMEs, GeM sellers, manufacturers, service providers, and tender consultants. It analyses tender documents, reconciles corrigenda, evaluates bidder eligibility against strict deterministic rules, flags commercial risks, and drafts pre-bid clarification questions.

## Key Features

- **Source-Linked Extraction**: Every requirement cites source document, page number, and section/clause.
- **5-Status Compliance Matrix**: `PASS`, `FAIL`, `NEEDS EVIDENCE`, `VERIFY`, `NOT APPLICABLE` — zero guesswork.
- **Corrigendum Reconciliation**: Chronologically tracks amendments and flags contradictions.
- **MSME & Startup Aware**: Checks Udyam / DPIIT Startup exemptions carefully (never assuming exemption where the tender restricts it).
- **Ready-to-Use Templates**: Includes CSV templates for compliance matrices and document checklists, plus a complete sample report.
- **No Built-In External Servers**: Contains no hidden network calls or portal scrapers; document processing depends on the connected AI agent and its model provider's data-handling policies.

## Package Contents

- `SKILL.md` — Core skill instructions and Agent Skills specification metadata.
- `LICENSE` — MIT License; free to use, modify and redistribute.
- `references/workflow.md` — Detailed 6-step execution workflow.
- `references/evaluation-rules.md` — Deterministic status assignment and MSME/turnover/experience rules.
- `references/output-schema.md` — Standard report structure and table schemas.
- `references/safety-guidelines.md` — Confidentiality, compliance, and anti-hallucination guardrails.
- `assets/compliance-matrix-template.csv` — Blank, reusable CSV compliance matrix template.
- `assets/document-checklist.csv` — Blank, reusable CSV document checklist template.
- `assets/examples/` — Fictional demonstration CSVs (`sample-compliance-matrix.csv`, `sample-document-checklist.csv`).
- `assets/sample-report.md` — Example output report on a synthetic GeM tender.
- `tests/` — 12+ QA test scenarios, synthetic fixtures, and verification results.

## Compatibility (dated evidence)

- **Historical live test:** Google Antigravity (`agy 1.4.2`) using synthetic Markdown tender fixtures on 2026-12-02.
- **Not live-tested for this portfolio:** Claude Code, Cursor, OpenAI Codex, and ChatGPT. For binary PDF/DOCX files, document reading depends on the host agent's built-in file tools (or plain-text/OCR fallback).

## Version

`1.0.0` (2026-12-02; historical regional package)


## License and access

This skill is free and open source under the repository MIT License. It is an India-specific regional pack within a global project.
