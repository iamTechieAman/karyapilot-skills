# ProofLoop — Agent Reliability Auditor

ProofLoop is a portable Agent Skill for reviewing AI agent systems, tool-enabled workflows, skill packages, and sanitized execution traces.

It checks the areas that usually get missed by prompt-only reviews:
- source and evidence traceability;
- prompt injection and untrusted content boundaries;
- tool permissions and approval gates;
- sensitive data, secrets, and privacy handling;
- retries, duplicate actions, partial failures, and recovery;
- regression test coverage and cross-runtime verification.

**It is not** a formal penetration test, security certification, legal opinion, or guarantee of reliable behavior.

## Package

- `SKILL.md` — workflow and trigger instructions.
- `references/` — evaluation framework, adversarial cases, and output schema.
- `assets/` — reusable report template.
- `tests/` — synthetic fixtures and expected outcomes.

## Current test status

The test cases are authored, but this starter pack does not claim they have been executed. See `tests/test-results.md`. Run the package through the repository validator and target runtime before release.

## License and access

MIT License. Free to use, modify, fork and redistribute. Behavioral test cases remain NOT RUN until executed in a named runtime.
