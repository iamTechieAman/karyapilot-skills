# Market Research Report — TenderLens India (`v1.0.0`)

**Prepared by:** KaryaPilot Labs
**Access Date:** 2026-12-02
**Target Marketplace:** MCP Market (`https://mcpmarket.com/sell`)

---

## 1. Marketplace & Ecosystem Findings (Verified)

1. **MCP Market (`mcpmarket.com`)**
   - Supports selling custom AI Agent Skills (`SKILL.md` open specification) via GitHub repository sync or standalone upload, with creator storefronts (`mcpmarket.com/@username`), custom per-install pricing, and versioned updates (accessed 2026-12-02).
   - **Observed Procurement Listing:** `GeM MCP Server (India Government e-Marketplace Bid Data for AI)` — focuses on crawling, searching, and exporting live/historical GeM bid listings into MongoDB/JSON.
   - **Unverified / Not Observed:** Exact install counts, conversion rates, or revenue figures for MCP Market skills are not publicly visible via web search and are marked **unverified**.

2. **Indian Tender SaaS & AI Competitors (Verified)**
   - **BidAssist (OfBusiness):** Tender discovery aggregator across GeM/CPPP/State portals. Publicly listed pricing includes a 3-day trial, ₹299/document pay-as-you-go download, entry advisory plans from ₹499, and multi-year plans up to ~₹14,000 (accessed 2026-12-02).
   - **Tender247 / BidControl247:** Enterprise tender intelligence + AI bid-prep companion. Custom/tiered annual pricing (mid-tier market standard ~₹10,000–₹30,000+/year) (accessed 2026-12-02).
   - **Tender Managers:** GeM-focused analytics & bid writing. Publicly listed annual plans: Basic ₹9,999/yr (3 bid analyses/mo), Pro ₹14,999/yr (15 bid analyses/mo), Research ₹29,999/yr (30 bid analyses/mo); 1:1 training ₹7,999–₹11,999 (accessed 2026-12-02).
   - **Specialized GeM AI Extensions (e.g., QuickBid/QuickLens, IndiaMART AI extensions):** Niche pricing intelligence / drafting tools starting around ₹2,500/month (accessed 2026-12-02).

---

## 2. Competitor Comparison Matrix

| Competitor | Primary Function | Target Audience | Public Pricing (Observed) | Key Limitations / Gap |
| :--- | :--- | :--- | :--- | :--- |
| **GeM MCP Server (MCP Market)** | Live GeM bid crawling & MongoDB export | Developers / AI engineers | Open / MCP server setup | Requires scraping + DB infra; does not perform clause-by-clause MSME compliance auditing |
| **BidAssist** | Tender discovery, alerts, doc downloads | Indian SMEs & contractors | ₹299/doc; ₹499–₹14,000 plans | Discovery-focused; limited local AI copilot for deep ATC vs. bidder evidence mapping |
| **Tender Managers** | GeM L1-L3 analytics & bid writing | GeM sellers | ₹9,999 – ₹29,999 / year | Recurring SaaS lock-in; strict monthly bid analysis caps (3–30/mo) |
| **TenderLens India (KaryaPilot Labs)** | **Local, source-linked bid-readiness & compliance skill** | **MSMEs, GeM sellers, consultants, AI teams** | **One-time / per-install skill (Proposed \$19–\$29)** | Does not scrape live portals; requires user-supplied PDF/DOCX/text |

---

## 3. Identified Market Gap (Hypothesis + Evidence)

- **Verified Fact:** Existing MCP Market offerings focus on *portal crawling/data retrieval* (`GeM MCP Server`), while Indian SaaS platforms charge ₹9,999–₹29,999/year primarily for *tender discovery* and capped cloud analyses.
- **Market Gap:** There is no lightweight **Agent Skills open-spec (`SKILL.md`)** product that runs inside a buyer's connected AI workspace (live-tested in Antigravity; spec-verified for Claude Code, Cursor, Codex, and ChatGPT) to turn downloaded tender PDFs + corrigenda + company profile into a **strict, source-linked, 5-status compliance matrix** without SaaS lock-in or portal credentials.
- **Hypothesis (Unverified until launch):** Tender consultants and MSMEs already using AI assistants will pay a modest one-time fee (\$19–\$29) for a deterministic, hallucination-resistant skill that saves hours of manual ATC/PQC reading and prevents costly disqualifications.
