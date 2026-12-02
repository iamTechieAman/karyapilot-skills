# Contributing to KaryaPilot Labs

We follow a disciplined 10-stage engineering lifecycle for every AI Agent Skill.

## Skill Engineering Standards

1. **Specification Compliance**: Every skill must live under `.agents/skills/<skill-name>/` with a valid `SKILL.md` containing YAML frontmatter (`name`, `description`, and optional `license`, `compatibility`, `metadata`, `allowed-tools`).
2. **Naming**: `name` must match the folder name, use lowercase `a-z`, digits `0-9`, and hyphens `-` only (max 64 characters).
3. **Progressive Disclosure**: Keep `SKILL.md` focused and readable; place deep rules, schemas, and guidelines in `references/`, reusable templates in `assets/`, and synthetic verification suites in `tests/`.
4. **No Fabrications**: Never invent tool capabilities, API keys, portal integrations, sales numbers, or passing test results.
5. **Security & Privacy**: Never commit credentials, tokens, or real customer documents. Use clearly labeled synthetic data in `tests/fixtures/`.

## Pull Request Checklist

- [ ] `python3 scripts/validate_skill.py .agents/skills/<skill-name>` passes with 0 errors.
- [ ] All 12+ QA test scenarios are documented in `tests/test-cases.md` and executed results recorded honestly in `tests/test-results.md`.
- [ ] `CHANGELOG.md` is updated with semantic version (`MAJOR.MINOR.PATCH`).
- [ ] Marketplace release materials in `releases/<skill-name>/` are up to date.
