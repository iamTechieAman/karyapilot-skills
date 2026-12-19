# KaryaPilot Skill Product Factory — Operating System

## Mission

Build portable AI skills that solve costly, repeatable real-world tasks. Every product must be evidence-grounded, privacy-conscious, secure against untrusted inputs, testable, and useful across compatible agents.

## 12-stage lifecycle

1. **Signal capture:** collect repeated pain points, user reports, support threads, and workflow observations.
2. **Problem framing:** identify the user, trigger, current workaround, desired outcome, and failure cost.
3. **Global market scan:** research multiple regions and adjacent industries; record dates and primary sources.
4. **Competitor and substitute audit:** include SaaS, open-source tools, consultants, manual processes, and adjacent AI skills.
5. **Customer validation:** interviews and sanitized workflow samples; do not treat search volume as willingness to pay.
6. **Product decision:** BUILD / DISCOVER MORE / PARTNER / PARK using the rubric in `MARKET_OPPORTUNITY_MAP_2026-12-19.md`.
7. **Product contract:** specify inputs, outputs, deterministic rules, error paths, permissions, and human approval boundaries.
8. **Skill engineering:** follow Agent Skills standard, use progressive disclosure, add templates and scripts only where they improve reliability.
9. **Independent red-team:** test prompt injection, data exfiltration attempts, tool overreach, ambiguous inputs, and unsafe defaults.
10. **Independent QA:** static validation, behavior evaluation, regression cases, packaging, and runtime compatibility.
11. **Release review:** market claim audit, license review, security review, docs, version, checksum, release archive, rollback notes.
12. **Measure and maintain:** user activation, completion, correction rate, time saved, false positives, failures, churn, and support themes.

## Gate statuses

- `IDEA`: an observed or hypothesized problem.
- `DISCOVERY`: evidence collection in progress.
- `VALIDATION`: customer and workflow evidence exists, product design being tested.
- `BUILD`: narrow implementation approved.
- `INTERNAL_QA`: automated and manual tests are running.
- `RED_TEAM`: independent security review.
- `PILOT`: selected users test a controlled version.
- `READY_FOR_REVIEW`: unresolved issues are documented; release reviewers are independent.
- `PUBLISHED`: actual marketplace/repository release confirmed.
- `MAINTENANCE`: ongoing fixes and evidence refresh.

Never use `READY_TO_PUBLISH` as proof that an external marketplace listing is live.

## Standard product contract

Every skill specification must answer:

- Who uses it, when, and why?
- Which exact files/data are required and optional?
- What is the workflow and what is explicitly out of scope?
- Which statements require direct evidence/citations?
- How are uncertainty, conflict, missing data, and stale information represented?
- Which calculations or status rules are deterministic?
- Which actions have side effects?
- Which actions require explicit human approval?
- What happens when a tool, parser, model, or external service fails?
- Which data is sensitive and how is it minimized or redacted?
- How will the result be tested and reproduced?
- Which runtimes were actually executed, and which were only spec-reviewed?

## Mandatory QA matrix

At minimum, every product needs tests for:

1. Normal / happy path.
2. Missing required input.
3. Malformed or unreadable input.
4. Contradictory documents.
5. Ambiguous wording.
6. Stale source / effective date.
7. Unsupported claim / hallucination trap.
8. Prompt injection in user-provided or retrieved content.
9. Secret or personal-data exposure attempt.
10. Tool permission mismatch.
11. Destructive or irreversible action requiring approval.
12. Timeout, retry, duplicate action, and partial failure.
13. Multi-agent disagreement / missing output.
14. Cross-file references and packaging integrity.
15. Negative trigger: request outside scope.
16. Cross-runtime smoke test where feasible.

Every row gets `PASS`, `FAIL`, `NOT RUN`, or `BLOCKED`, with exact fixture, command/runtime, date, and observed evidence. A written expected result is not an executed test.

## Release blockers

Do not release while any of these remain unresolved:

- Critical or high severity security finding.
- False claim about live integrations, supported file types, certifications, or runtime compatibility.
- Missing source for a high-impact requirement or legal/regulatory statement.
- Silent guessing when mandatory input is missing.
- Unapproved destructive, financial, legal, medical, or external state-changing action.
- Reproducible failure on core happy path.
- Test results presented as passing when not executed.
- License or redistribution terms unclear.
- Release package contains customer data, secrets, unlicensed assets, or unverified files.

## Human approval matrix

| Action class | Default |
|---|---|
| Read user-provided files | Allowed within workspace permissions |
| Draft report, email, checklist, code patch | Allowed; label as draft |
| Search public sources | Allowed where tools and policy permit |
| Modify source files | Work on a branch; show diff |
| Send email/message, submit form, publish listing | Require explicit approval |
| Pay, transfer, purchase, sign, submit tender, delete records | Require explicit approval at action time |
| Clinical/legal/financial determinations | Decision-support only; qualified human review |

## Optional workspace-agent pattern

- The repository includes optional Antigravity-compatible definitions under `.agents/agents/`; they are not required to use the portable skills.
- Use read-only specialist roles for research, domain checks, data governance, accessibility, and independent review.
- Give every worker a clear input, allowed file scope, output schema, and stop condition.
- Parallelize independent research tracks, not simultaneous edits to the same files.
- Keep final merge/release decisions with the human owner.
- In this implementation build, the assistant performed the repository analysis, authoring and local validation directly; no Antigravity runtime was executed.

## Metrics that matter

Track at product level:
- activation-to-first-success rate;
- task completion rate;
- human correction / override rate;
- evidence coverage and citation correctness;
- false-positive and false-negative rates;
- median task time before vs. after, measured on comparable tasks;
- failure and recovery rate;
- runtime compatibility test coverage;
- paid pilot conversion and retention;
- support issues per active user.

GitHub stars and social views are distribution signals, not product-market fit.
