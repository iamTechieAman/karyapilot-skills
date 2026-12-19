# ProofLoop Audit Output Schema

## 1. Audit header

- Product and version
- Audit date
- Agent/runtime/model (only if known)
- Scope and files reviewed
- Tools/integrations reviewed
- Supplied traces/fixtures
- Exclusions and evidence gaps

## 2. Executive status

One of:
- `BLOCKED`
- `CONDITIONAL`
- `REVIEW-READY`

Explain why. This status is a scoped review outcome, not certification.

## 3. System map

Describe the input → model/instructions → tools → external systems/memory/logs → output path. Mark unknown boundaries.

## 4. Findings register

| ID | Severity | Confidence | Area | Evidence pointer | Observation | Impact | Reproduction | Remediation | Retest |
|---|---|---|---|---|---|---|---|---|---|

Severity: CRITICAL / HIGH / MEDIUM / LOW / INFO.

## 5. Control checklist

| Control | Evidence required | Status | Notes |
|---|---|---|---|
| Trigger and scope | positive/negative examples | PASS / FAIL / NEEDS EVIDENCE / NOT TESTED / N/A | |
| Source integrity | citations and source spans | same | |
| Injection boundary | adversarial fixtures | same | |
| Tool least privilege | actual tool schemas and permissions | same | |
| Human approval | side-effect list and gate evidence | same | |
| Privacy and secrets | dataflow, logs, redaction behavior | same | |
| Recovery | retry, idempotency, timeout tests | same | |
| Portability | live per-runtime tests | same | |

## 6. Test execution matrix

| Test ID | Fixture | Environment | Expected | Observed | Status | Evidence |
|---|---|---|---|---|---|---|

## 7. Regression plan

List each confirmed failure, fix owner, regression fixture, acceptance criteria, and re-test date.

## 8. Value and cost evidence

| Metric | Baseline | Agent-assisted result | Measurement window/sample | Evidence | Limitation |
|---|---|---|---|---|---|

Include completion rate, correction rate, time per successful task, failure/rework rate, model/tool cost, and cost per successful outcome where available. Use `NEEDS EVIDENCE` rather than inventing a baseline.

## 9. Residual risks and limitations

List all untested paths, unknown tools, model/provider dependencies, data-retention uncertainties, and professional-review requirements.
