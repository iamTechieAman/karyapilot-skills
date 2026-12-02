# Marketplace Listing Package — TenderLens India (`v1.0.0`)

1. **Product Name:** TenderLens India
2. **Tagline:** Government Tender Bid-Readiness Copilot for Indian MSMEs, GeM Sellers & Tender Consultants
3. **SEO Short Description (≤160 chars):**
   Analyse Indian GeM/CPPP tender PDFs, reconcile corrigenda, check MSME eligibility, and generate source-linked compliance matrices inside your AI agent.
4. **Complete Product Description:**
   Stop losing hours—or getting disqualified—over missed ATC clauses and unread corrigenda. **TenderLens India** by **KaryaPilot Labs** is a professional AI Agent Skill built to the Agent Skills open specification (`SKILL.md`). Drop in your downloaded GeM, CPPP, PSU, or State tender documents alongside your company profile, and TenderLens India extracts every eligibility, financial, technical, EMD, and documentation requirement with exact document, page, and clause citations. Every requirement is evaluated using five strict, non-hallucinating statuses (`PASS`, `FAIL`, `NEEDS EVIDENCE`, `VERIFY`, `NOT APPLICABLE`), accompanied by a mandatory document checklist, commercial risk register, and copy-paste pre-bid clarification questions. TenderLens India makes no hidden network calls of its own; document processing depends on your connected AI agent and its model provider.
5. **Target Customer Profile:**
   - Indian MSMEs and Udyam-registered Micro/Small enterprises bidding on GeM and CPPP.
   - Manufacturers, OEMs, and authorized distributors preparing technical bids.
   - Tender consultants and bid managers handling multiple client RFPs.
   - Service providers evaluating PSU and State e-Procurement NITs.
6. **Feature List:**
   - Source-linked extraction (Document + Page + Section/Clause on every finding).
   - Chronological corrigendum reconciliation & contradiction detection.
   - Deterministic 5-status Compliance Matrix (`PASS`, `FAIL`, `NEEDS EVIDENCE`, `VERIFY`, `NOT APPLICABLE`).
   - MSME (Micro/Small vs. Medium) & DPIIT Startup exemption verification without blind assumptions.
   - EMD, Tender Fee, PBG, and 80/50/40 past-experience rule checks.
   - Commercial & SLA risk register (LD, payment cycles, delivery conflicts).
   - Ready-to-submit pre-bid clarification questions.
   - Reusable CSV templates (`compliance-matrix-template.csv`, `document-checklist.csv`).
7. **Requirements & Compatibility:**
   - Live-tested in Google Antigravity (`agy 1.4.2`).
   - Specification-verified against the Agent Skills (`SKILL.md`) open standard for Claude Code, Cursor, OpenAI Codex, and ChatGPT (not live-executed in those third-party runtimes).
   - Requires PDF/DOCX reading capability in the host agent (or plain text / OCR fallback).
   - Zero external API keys, databases, or GeM login credentials required; processing depends on the connected AI agent and its model provider.
8. **Installation Guide:**
   - **Option A (MCP Market / CLI Sync):** Install directly from MCP Market into your `.agents/skills/` or agent skills directory.
   - **Option B (Manual / GitHub):** Copy `.agents/skills/tenderlens-india/` into your workspace `.agents/skills/` folder or upload `SKILL.md` to your agent's custom skills settings.
9. **Usage Examples:**
   - *"Use TenderLens India to check if `msme-profile.md` qualifies for `gem-bid.pdf` after `corrigendum-1.pdf`."*
   - *"Extract all PQC eligibility, EMD, and mandatory annexures from `nit-tender.pdf` and draft pre-bid clarifications."*
10. **Demo Workflow:**
    1. Provide `Base Tender` + `Corrigendum` + `Company Profile`.
    2. Agent inventories files and reconciles amendments chronologically.
    3. Agent outputs Executive Bid-Readiness (`GO` / `CONDITIONAL GO` / `NO-GO` / `INSUFFICIENT EVIDENCE`), Compliance Matrix, Document Checklist, Risk Register, and Pre-Bid Questions.
11. **Limitations:**
    - Does not connect to or scrape live GeM/CPPP portals.
    - Scanned image-only PDFs require OCR before text extraction.
    - Decision-support only; does not replace legal/CA sign-off or guarantee bid award.
12. **Support FAQ:**
    - *Q: Do I need to share my GeM password or DSC?* No. Never share portal credentials; TenderLens India works purely on downloaded documents.
    - *Q: What if I don't have a written company profile yet?* Run it on the tender alone—it will extract all requirements and mark bidder-specific checks as `NEEDS EVIDENCE`.
    - *Q: Can it guarantee I will pass technical evaluation?* No. Final evaluation rests with the buyer's Tender Evaluation Committee (TEC).
13. **Changelog:**
    - `v1.0.0` (2026-12-02): Initial commercial release with full `SKILL.md`, 4 reference guides, 2 CSV templates, sample report, and 14 QA test cases.
14. **Suggested Category:** Business Automation / Procurement & Legal Compliance
15. **Relevant Search Tags:** `indian-tenders`, `gem-india`, `cppp`, `msme`, `rfp-analysis`, `compliance-matrix`, `bid-management`, `procurement`, `business-automation`, `tenderlens`
16. **Approved Pricing:** \$19 USD Introductory Launch Price / \$29 USD Standard Price (One-Time / Per-Install) — owner-approved 2026-12-02 (see `pricing-recommendation.md`).
17. **Listing Preview Assets / Image Brief:**
    - **Card 1 (Hero):** Clean dark-slate & saffron/teal KaryaPilot Labs banner showing "TenderLens India — Government Tender Bid-Readiness Copilot" with a visual flow: `Tender PDF + Corrigendum + MSME Profile → Source-Linked Compliance Matrix (PASS / FAIL / VERIFY)`.
    - **Card 2 (Matrix Preview):** Crisp screenshot/mockup of the 8-column Compliance Matrix table and `CONDITIONAL GO` summary badge (using synthetic data from `assets/sample-report.md`).
    - **Card 3 (Risk & Clarifications):** Preview of the Commercial Risk Register and copy-paste Pre-Bid Clarification Questions.
