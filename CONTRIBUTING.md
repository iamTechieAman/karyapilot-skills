# Contributing to KaryaPilot Labs

Thank you for helping build free, useful, reliable AI skills. Contributions are welcome from every country, industry, technical background, and language community.

## What you can contribute

- New skills for real, repeatable workflows in any field.
- Domain and jurisdiction packs backed by current primary sources.
- Runtime adapters and compatibility tests for AI clients and agent frameworks.
- Improvements to scripts, schemas, examples, tests, accessibility, translations, and documentation.
- Reproducible bug reports, security research using synthetic data, and user-experience feedback.

You do not need to be a professional software engineer to contribute. Domain experts, translators, educators, researchers, designers, QA testers, and users are welcome.

## Project principles

1. **Free access:** no skill, fix, or documentation is placed behind a payment or sponsorship gate.
2. **Open license:** contributions are submitted under the repository's MIT License. Contributors retain copyright in their contributions while granting the permissions described by that license.
3. **Evidence over claims:** distinguish observed behavior, primary-source facts, hypotheses, and unknowns.
4. **Global by default:** identify geography, language, units, time zones, jurisdiction and effective date where relevant. Never apply one country's rules to another.
5. **Technology neutrality:** prefer provider-neutral workflows and capability detection. Isolate vendor-specific adapters.
6. **Safety and privacy:** use synthetic or explicitly authorized, redacted data. Do not commit real secrets, customer records, personal data or confidential documents.
7. **Human control:** never introduce unapproved payments, legal/medical decisions, destructive actions, external messages, submissions or production writes.
8. **Honest testing:** a documented test is not a passed test. Use PASS, FAIL, NOT RUN or BLOCKED with exact evidence.

## How to contribute

1. Search existing issues and pull requests to avoid duplicate work.
2. Open an issue describing the user, beneficiary, workflow, pain, current workaround, geography/sector, evidence, and expected outcome.
3. For a new skill, propose the scope before implementing a broad feature.
4. Fork the repository and create a focused branch.
5. Keep changes narrow; do not reformat or overwrite unrelated work.
6. Add or update synthetic test cases and run the relevant local checks.
7. Open a pull request using the template and clearly list limitations and unrun checks.

## Skill package standard

Place each portable skill in .agents/skills/<kebab-case-name>/ with:

- SKILL.md with YAML frontmatter and concise, explicit triggers.
- README.md with purpose, installation, limitations and version.
- references/ for detailed protocols, standards, schemas and domain rules.
- assets/ for reusable templates and safe example outputs.
- tests/test-cases.md with positive, negative, adversarial and failure scenarios.
- tests/test-results.md with exact execution evidence; mark unrun cases NOT RUN.
- A small deterministic helper only when it materially improves correctness and is testable.

Include source URLs, publisher, access date, jurisdiction, version/effective date and applicability for external rules. Separate global principles from country-specific packs.

## Pull request checks

Before requesting review:

- [ ] Explain the real-world problem and intended user outcome.
- [ ] State scope, geography, sector, languages and technology/runtime dependencies.
- [ ] Add positive, negative, malformed-input, prompt-injection and failure tests.
- [ ] Run python3 scripts/validate_repository.py.
- [ ] Run python3 scripts/test_quality_tools.py.
- [ ] Run relevant helper tests and report exact counts.
- [ ] Verify internal links and package ZIP extraction/checksums.
- [ ] Check for secrets, personal data, licenses and third-party notices.
- [ ] Update README, relevant docs and CHANGELOG.
- [ ] List runtimes actually tested; do not claim universal compatibility.
- [ ] Identify professional review and human approval boundaries.

## Security reports

Do not open public issues containing exploitable details, secrets, personal information or customer data. Follow SECURITY.md and use GitHub private vulnerability reporting where enabled.

## Community conduct

By participating, you agree to CODE_OF_CONDUCT.md. Be respectful, constructive and inclusive across time zones, languages, countries, skills and backgrounds.

## Maintainer decisions

Maintainers may request changes, decline unsafe or unsupported work, or delay releases until evidence is sufficient. Sponsorship does not affect review priority or acceptance. Decisions should be explained with technical, evidence, safety or scope reasons.
