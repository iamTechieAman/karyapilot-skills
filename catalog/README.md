# Global Skill Blueprint Registry

**Version:** 0.1.0  
**License:** MIT  
**Initial curated set:** 112 skill blueprints across 28 professional domains.

This registry helps the community decide what to build next. A blueprint is **not** a shipped Agent Skill, is not installable, and is not tested behavior. Each proposal describes an intended job, inputs, workflow, outputs, guardrails and validation requirements. A real skill must receive its own directory, SKILL.md, assets/references as needed, test cases, executed test evidence, runtime notes and release review.

## Status vocabulary

- `BLUEPRINT_ONLY`: proposed workflow specification, not implemented.
- `UNDER_DEVELOPMENT`: code/instructions are being authored.
- `STATIC_VALIDATED`: package structure and static rules passed.
- `BEHAVIOR_TESTED`: declared behavior tests were actually run in a named environment.
- `READY_FOR_REVIEW`: required independent reviews complete.
- `PUBLISHED`: an actual release destination confirms publication.

## Why not generate 100,000 entries immediately?

A large count without distinct workflows, evidence, safety checks and maintenance would make discovery worse. This registry grows in reviewable batches. Contributors should merge a blueprint only when it describes a distinct user problem and has enough detail to validate.

See [Global Domain Taxonomy](../docs/GLOBAL_DOMAIN_TAXONOMY.md), [Product Factory Quality Gates](../docs/FACTORY_QUALITY_GATES.md), and [Contribution Guide](../CONTRIBUTING.md).
