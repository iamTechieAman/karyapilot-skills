# Security & Compatibility Report — TenderLens India (`v1.0.0`)

**Audit Date:** 2026-12-02
**Status:** `PASS`

## 1. Security Review
- **Credentials & Secrets:** Automated regex scan (`scripts/validate_skill.py`) across all 20 files in `.agents/skills/tenderlens-india/` found **0** API keys, tokens, or private keys.
- **Network & Processing Dependency:** Zero hidden network requests, zero telemetry, and zero external API calls inside the skill itself. Document processing and data retention depend on the connected AI agent and its model provider's policies.
- **Portal & Credential Boundaries:** `SKILL.md` and `references/safety-guidelines.md` explicitly prohibit requesting GeM/CPPP passwords, OTPs, or DSC PINs, and prohibit impersonating government bodies.
- **Data Privacy:** All QA fixtures in `tests/fixtures/` and `assets/sample-report.md` use clearly labeled **synthetic, fictional** data. No real customer documents are included.

## 2. Agent Compatibility Matrix

| Agent / Platform | Verification Level | Result | Notes & Capability Dependencies |
| :--- | :--- | :--- | :--- |
| **Google Antigravity** (`agy 1.4.2`) | **Live Tested** (2 subagent runs: `c3b5d047`, `742ba69f`) | `PASS` | Native `.agents/skills/` discovery & file tools verified on synthetic Markdown fixtures |
| **Claude Code** (`2.1.80` installed) | **Spec-Verified** (not live-executed) | `Compatible (Unverified Live)` | Compliant with `SKILL.md` YAML frontmatter & progressive disclosure |
| **Cursor** | **Spec-Verified** (not installed locally) | `Compatible (Unverified Live)` | Compliant with Agent Skills open spec |
| **OpenAI Codex** | **Spec-Verified** (not installed locally) | `Compatible (Unverified Live)` | Compliant with `SKILL.md` standard |
| **ChatGPT** | **Spec-Verified** (not installed locally) | `Conditional` | Binary PDF/DOCX reading depends on host file-reader; plain text fallback documented |
