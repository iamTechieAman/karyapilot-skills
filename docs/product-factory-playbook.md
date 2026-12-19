# KaryaPilot Labs — Open Skill Product Factory Playbook

## Mission

Create free, open-source, portable AI skills for real workflows across every field and technology. The product factory is global by default, evidence-led, privacy-conscious and community-maintained.

## Lifecycle

1. Capture a specific user pain point, not a vague industry label.
2. Identify user, beneficiary, buyer (if any), trigger, frequency, current workaround and failure consequence.
3. Research at least two geographies or explain why the workflow is deliberately local.
4. Compare manual methods, open-source tools, SaaS, consultants and existing AI capabilities.
5. Validate with interviews or observed/sanitized workflows; never fabricate demand.
6. Design inputs, outputs, deterministic checks, human approvals and failure modes.
7. Build a portable Agent Skill with progressive disclosure and modular optional adapters.
8. Add positive, negative, malformed, prompt-injection and failure tests.
9. Run independent security, data-governance, domain, accessibility and QA reviews as appropriate.
10. Publish free packages, reproducible demos, checksums, limitations and maintenance ownership.
11. Measure task completion, corrections, time/cost per successful task and repeat usage.
12. Maintain regional rule packs and runtime adapters as upstream standards change.

## Product contract

Every skill must specify:
- target users and clear positive/negative activation triggers;
- required and optional inputs;
- workflow and decision rules;
- output schema, evidence and uncertainty;
- privacy classification and external data flow;
- permitted tools and side effects;
- human approval checkpoints;
- failure and recovery behavior;
- supported runtime capabilities and test evidence;
- exclusions and professional-review limits;
- ownership, version, tests and maintenance cadence.

## Global-first rules

- Use SI/locale-aware units while preserving source units and conversion basis.
- Record time zone and event/effective/publication dates separately.
- Use ISO currency codes and never combine currencies without a supplied, dated FX basis.
- Identify country, state, authority and entity applicability for legal/regulatory/procurement rules.
- Keep jurisdiction packs separate and source-linked.
- Support translation without silently changing legal or technical meaning.
- Use technology/provider-neutral core instructions with optional adapter folders.

## Free and open rules

- All skills and tools in this repository remain free under the MIT License.
- No paid feature split, per-install fee, subscription, or sponsor-only access.
- Optional sponsorship supports maintenance and never changes roadmap priority or contributor treatment.
- Third-party model, cloud, API and hosting costs may be charged by those providers, not by this repository.
- Contributions are accepted under the MIT License and reviewed against public quality/safety criteria.

## Quality and release gates

A written test plan is not evidence of execution. Mark every scenario PASS, FAIL, NOT RUN or BLOCKED with a date, fixture, runtime/version and observed result. Unresolved critical/high issues block release. Do not claim certification, market validation, universal compatibility or measured savings without evidence.
