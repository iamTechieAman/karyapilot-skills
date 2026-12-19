# AI Intelligence and Human-Centred Workflow Playbook

KaryaPilot does not claim to increase model weights, intelligence scores or hidden capabilities. A well-designed skill or prompt makes an existing model more effective by giving it the right context, procedures, evidence, tools, constraints and evaluation loop.

## 1. The quality equation

**Useful AI output = relevant context + clear goal + reliable evidence + explicit constraints + suitable tools + verification + human judgement.**

A longer prompt is not automatically better. Supply the smallest context that changes the answer.

## 2. The seven-part task frame

1. **Person and outcome:** Who will use the result and what real decision or task should it support?
2. **Context:** Give the relevant organization, workflow, country, time period, audience, terminology and current process.
3. **Inputs:** List files, records, APIs, systems and required fields. Say what is missing.
4. **Procedure:** Describe the steps, calculations, comparisons, matching rules and decision points.
5. **Evidence:** Require source locations, event dates, publication dates, effective dates, calculations and confidence limits.
6. **Output contract:** Specify the exact report, table, code patch, checklist, schema or conversation style.
7. **Validation and control:** Define test cases, failure behavior, approval steps, privacy rules and rollback.

## 3. How skills improve consistency

- Put concise activation triggers and prerequisites in SKILL.md frontmatter.
- Keep the primary task procedure in SKILL.md.
- Put long schemas, domain rules, examples and checklists in linked reference files.
- Add deterministic scripts only when they improve arithmetic, matching or validation.
- Provide positive, negative, malformed, adversarial and recovery test cases.
- Make skills composable; avoid assuming the skill is the only capability loaded.
- Version skill content and explain changed behavior.

## 4. Humanise AI output

- Write for the reader's actual knowledge level.
- Lead with the useful answer, then show evidence and decisions.
- Use plain language, natural transitions and concrete examples.
- Avoid generic praise, filler, exaggerated certainty, fake empathy and repetitive conclusions.
- Explain unavoidable technical terms in one sentence.
- Ask one focused question only when a missing fact changes the result materially.
- Do not disguise uncertainty or make up personal experience.
- Preserve the author's voice when editing user-provided work.

## 5. Evidence and reasoning discipline

Ask the model to distinguish:
- directly observed facts;
- statements from a named source;
- calculations from supplied values;
- interpretation or judgement;
- hypothesis or forecast;
- unknown, conflicting or stale information.

For research, record the source owner, exact URL, access date, publication date, event date and effective date as separate fields where relevant. Never invent citations or imply that a source was read when it was not.

## 6. Make tools useful without overreach

Before using a tool, verify that it exists in the active host, supports the required input and is authorized. Check the returned value, not just the call status. Do not silently substitute a different tool with different permissions. Do not request or commit credentials.

Require explicit approval for payments, purchases, submissions, external messages, public posting, production writes, deletions or other irreversible actions.

## 7. Evaluation loop

1. Define the user task and success criteria before writing a prompt.
2. Build a synthetic representative fixture.
3. Record an expected result and known edge cases.
4. Execute in a named model, client and version.
5. Compare the result with the expected evidence.
6. Record false claims, omissions, unsafe tool calls and confusing language.
7. Update instructions and add a regression case.
8. Re-run the full relevant test set and preserve the evidence.

A test plan is not a test result. An unexecuted case remains NOT RUN.

## 8. Prompt engineering anti-patterns

Avoid:
- asking the model to “be 100% accurate” without verification criteria;
- using giant role descriptions instead of task-specific context;
- telling the model to invent missing data or citations;
- hiding risks behind “act autonomously”;
- rephrasing the same prompt thousands of times to inflate a library;
- using chain-of-thought disclosure as a quality proxy;
- treating a confident answer as a verified answer;
- making a legal, medical, financial or safety decision without qualified review.

## 9. Domain and locale adaptation

Every prompt or skill should specify jurisdiction and source date where legal, tax, financial, procurement, privacy or safety rules matter. Adapt currency, units, calendar, language, accessibility and audience expectations; do not silently apply one region's rules globally.

## 10. Use the fieldwise library

The initial prompt collection is in [prompt-library/prompts.json](../prompt-library/prompts.json), and skill proposals are in [catalog/skill-blueprints.json](../catalog/skill-blueprints.json). Both are original KaryaPilot-authored starter collections. They are deliberately small enough to review and test; they are not a claim of 100,000 completed assets.

## 11. Responsible authorship and originality

Write new prompts from clearly stated tasks and public domain knowledge. Do not copy paid prompt packs, vendor-owned text, private content or third-party skill code. Cite sources for factual claims. Remove identifying data from examples.

No responsible author can guarantee a zero similarity score from every plagiarism checker. Similar phrases, standard technical language and common instructions may naturally overlap. Review provenance, licenses and citations rather than promising a detector score.
