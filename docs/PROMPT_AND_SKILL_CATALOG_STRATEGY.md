# Prompt and Skill Catalogue Strategy

**Current inventory:** 112 prompt templates and 112 skill blueprints across 28 professional domains.

A blueprint is not an installable skill. A prompt template is not a tested agent. The shipped package count is recorded separately in the root README and release-readiness report.

## Scaling beyond the current library

The 100,000-entry idea is treated as a long-term capacity target, not a current product claim. Mass-producing near-identical text creates search noise and increases maintenance risk. KaryaPilot grows in reviewable batches, and only admits items that solve distinct user workflows.

## Catalogue layers

| Layer | Path | Meaning |
|---|---|---|
| Prompt templates | `prompt-library/prompts.json` | Reusable text workflows; no default runtime test claim |
| Skill blueprints | `catalog/skill-blueprints.json` | Future-product proposals; not installable |
| Shipped skills | `.agents/skills/` | Actual packages with per-skill evidence |
| Workspace agents | `.agents/agents/` | Specialist definitions; static config checks are not live behavior |
| Claude Code export | `scripts/export_claude_code.py` | Generates project-local skills and subagents for real runtime testing |

## Admission criteria

Every new item should have a distinct user problem, explicit trigger, purpose, required inputs, domain workflow, outputs, privacy and safety guardrails, human approval boundaries, positive and negative tests, provenance and a truthful status.

Reject shallow wording variations, duplicate workflows, unsupported factual claims and copied proprietary prompt packs.

## Originality and similarity

The repository tests IDs and exact duplicate prompt strings. A near-duplicate heuristic can flag highly overlapping text, but no automated similarity score proves an item is plagiarism-free. Record sources and license notices, inspect high-similarity pairs manually, and never claim legal or plagiarism certification from a uniqueness check.

## Growth roadmap

1. Improve the current 112 prompts and 112 blueprints using feedback, source hygiene and deduplication.
2. Prioritize the strongest 10–20 problems and implement focused skills.
3. Add language, locale and jurisdiction packs only with source coverage and tests.
4. Build search, tags, versioning and compatibility metadata.
5. Scale to 1,000, 10,000 and potentially 100,000 only when curation, uniqueness, testing and maintenance capacity support it.

Counts must always be derived from the actual data. Never market a blueprint as a shipped skill, a prompt as a tested agent, or a static export as live integration.
