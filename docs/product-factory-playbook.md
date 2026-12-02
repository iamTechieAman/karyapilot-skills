# KaryaPilot Labs — Skill Product Factory Playbook

This Standard Operating Procedure (SOP) defines how **KaryaPilot Labs** turns a business opportunity into a commercial, QA-verified AI Agent Skill.

## 10-Stage Lifecycle

1. **IDEA** — Identify a high-value, distinct problem in Categories A–E (no generic prompt wrappers).
2. **MARKET RESEARCH** — Audit `mcpmarket.com` and competing SaaS/open-source solutions. Record sources, access dates, pricing, and clearly separate verified facts from hypotheses.
3. **COMPETITOR ANALYSIS** — Compare capabilities, target audience, pricing, documentation quality, and missing features to isolate a defensible market gap.
4. **PRODUCT DESIGN** — Define inputs, outputs, deterministic status rules, fallback behavior, security boundaries, and external integration requirements.
5. **SKILL ENGINEERING** — Author `SKILL.md` (Agent Skills open spec) using progressive disclosure (`references/`, `assets/`).
6. **IMPLEMENTATION** — Build templates, schemas, and any deterministic helper scripts.
7. **TESTING** — Author 12+ synthetic test cases, run automated validator (`scripts/validate_skill.py`), execute behavioral verification, and record honest results.
8. **PACKAGING** — Generate marketplace listing copy, pricing recommendation, security/compatibility report, submission guide, and versioned release ZIP.
9. **LISTING PREPARATION** — Verify GitHub sync readiness and `SKILL.md` standalone upload readiness for MCP Market (`https://mcpmarket.com/sell`).
10. **RELEASE** — Transition status from `DRAFT` → `UNDER DEVELOPMENT` → `TESTED` → `READY FOR REVIEW` → `READY TO PUBLISH` → `PUBLISHED` (only after owner approval and marketplace confirmation).
