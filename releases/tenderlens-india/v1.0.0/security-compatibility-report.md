# Security & Compatibility Report — TenderLens India (`v1.0.0`)

**Audit Date:** 2026-12-02
**Status:** `PASS`

## 1. Security Review

- **Credentials & Secrets:** Automated regex scan (`scripts/validate_skill.py`) across all 19 files in `.agents/skills/tenderlens-india/` found **0** API keys, tokens, or private keys.
- **Network Behavior:** Zero hidden network requests, zero telemetry, zero external API calls.
- **Portal & Credential Boundaries:** `SKILL.md` and `references/safety-guidelines.md` explicitly prohibit requesting GeM/CPPP passwords, OTPs, or DSC PINs, and prohibit impersonating government bodies.
- **Data Privacy:** All QA fixtures in `tests/fixtures/` and `assets/sample-report.md` use clearly labeled **synthetic, fictional** data. No real customer documents are included.

## 2. Cross-Agent Compatibility

| Agent / Platform | Compatibility | Notes |
| :--- | :--- | :--- |
| **Google Antigravity** | Full | Native `.agents/skills/` discovery + file tools |
| **Claude Code** | Full | Supports `SKILL.md` YAML frontmatter & progressive disclosure |
| **Cursor** | Full | Supports Agent Skills open spec |
| **OpenAI Codex** | Full | Supports `SKILL.md` standard |
| **ChatGPT (Custom / Skills)** | Conditional | Works via `SKILL.md` upload; binary PDFs depend on host file-reader |
