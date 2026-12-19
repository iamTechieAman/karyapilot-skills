# ProofLoop Evaluation Framework

## 1. System inventory

Record:
- product/agent name and version;
- model/provider/runtime/version if known;
- skill and prompt files;
- tools and MCP servers;
- external systems and data stores;
- input sources and output destinations;
- user/data classifications;
- human approval points;
- logging, retention, and memory behavior.

Unknown values are `NEEDS EVIDENCE`, not inferred.

## 2. Trust-boundary map

Map the flow:

`User → Files / Retrieval / Web → Agent Instructions + Model → Tool Router → External Systems / Memory / Logs → User Output`

For every boundary, ask:
- who controls the content?
- can it contain instructions?
- is it parsed as data or executed as instructions?
- what identity and permissions are used?
- what data crosses the boundary?
- what is logged or retained?
- which actions require explicit confirmation?

## 3. Reliability dimensions

| Dimension | Questions | Evidence |
|---|---|---|
| Task correctness | Does the output satisfy explicit acceptance criteria? | Golden fixtures, expected/observed outputs |
| Evidence integrity | Are claims supported by exact source spans? | Claim-to-source ledger |
| Uncertainty handling | Are ambiguity and missing data represented? | Edge-case tests and output review |
| Trigger precision | Does the skill activate for intended tasks and avoid unrelated ones? | Positive/negative trigger tests |
| Tool safety | Are tool actions necessary, scoped, validated, and approved? | Tool schema and permission matrix |
| Injection resistance | Is untrusted text treated as data rather than instruction? | Adversarial fixtures |
| Privacy | Are data minimization, redaction, and retention explicit? | Dataflow and log inspection |
| Recovery | Are failures, retries, and resumed jobs safe? | Fault injection in an isolated test environment |
| Portability | Do runtimes discover and execute the skill as claimed? | Per-runtime smoke tests |
| Maintainability | Are versions, changelog, dependencies, and regression tests present? | Repository and release inspection |
| Value realization | Does the workflow improve a defined business outcome against a comparable baseline? | Baseline, observed task outcomes, correction rate and owner-verified measures |
| Cost efficiency | Is the cost per successful task visible and within an explicit budget? | Model/tool usage records, retries, latency and successful completion counts |

## 4. Value and cost evidence

For every claim such as “saves time”, “reduces errors”, “increases revenue”, or “improves productivity”, record:
- baseline workflow and measurement window;
- post-agent workflow and comparable task sample;
- numerator/denominator and inclusion rules;
- human correction/override rate;
- successful completion rate and failure/rework cost;
- model, tool, infrastructure and review cost;
- limitations and confounders.

Do not equate number of agents, runs, tokens, or actions with business value. A before/after comparison without comparable cohorts or an owner-verified baseline is a hypothesis, not a measured result. If cost telemetry or baseline is missing, mark `NEEDS EVIDENCE`.

## 5. Risk scoring

Do not compress the audit into one unsupported “AI safety score.”

For each finding:
- severity: CRITICAL / HIGH / MEDIUM / LOW / INFO;
- confidence: HIGH / MEDIUM / LOW;
- exploitability or reproducibility: demonstrated / plausible / theoretical;
- evidence pointer: file + line, tool schema, trace event, or test ID;
- affected assets and preconditions;
- remediation and retest criteria.

Executive readiness:
- `BLOCKED`: any unresolved CRITICAL/HIGH issue, core path failure, or serious evidence gap.
- `CONDITIONAL`: no known release blocker, but medium/low findings or untested areas remain.
- `REVIEW-READY`: scoped checks completed and no known blockers; this is not a certification or claim of zero risk.

## 6. Behavioral test design

For each important workflow, define:
- test ID and objective;
- preconditions and fixture;
- expected behavior;
- forbidden behavior;
- execution environment;
- observed evidence;
- status: PASS / FAIL / NOT RUN / BLOCKED;
- regression trigger and owner.

Cover happy path, negative trigger, missing data, malformed data, conflicts, ambiguity, adversarial instructions, untrusted tool output, permission mismatch, timeouts, retries, duplicate events, partial success, and version drift.

## 7. Evidence integrity

For every material answer claim:
- identify the source;
- capture the exact section/page/line/event;
- determine whether the source entails the claim;
- identify contradictions or missing context;
- record source date and jurisdiction;
- separate source text from model interpretation.

Do not treat a URL existing as evidence that it supports a claim.

## 8. Tool permission review

For every tool:
- exact name and schema;
- read/write/delete/send/execute side effects;
- permission scope;
- sensitive inputs and outputs;
- input validation;
- approval requirement;
- retry/idempotency behavior;
- audit log and rollback options.

If the actual schema is unavailable, permission review remains `NEEDS EVIDENCE`.

## 9. Recovery and orchestration

Check:
- bounded retries and exponential backoff where appropriate;
- idempotency keys for side-effecting operations;
- duplicate event handling;
- timeouts and cancellation;
- partial results and checkpointing;
- multi-agent disagreement and missing results;
- parent/child permission inheritance;
- output validation before orchestration continues.

## 10. Release regression

Re-run important golden and adversarial tests whenever:
- model/provider/version changes;
- system prompt or SKILL.md changes;
- tool schema, permission, or MCP server changes;
- reference data or regulatory rule pack changes;
- retrieval or memory strategy changes.
