# PromptFoundry

**Version:** 0.1.0  
**Status:** UNDER DEVELOPMENT  
**License:** MIT

PromptFoundry is KaryaPilot's prompt-engineering skill. It creates original, human-centred and testable prompts for professional workflows, then defines how to evaluate them.

## Use it for

- Claude, ChatGPT, Gemini, Codex, Cursor and local assistant prompt drafts.
- System/developer/user instruction design.
- Domain-specific prompt templates.
- Prompt debugging, rewriting, evaluation and regression plans.
- Building and maintaining structured prompt libraries.

## Files

- `SKILL.md`: triggers, workflow and safety boundaries.
- `references/prompt-quality-framework.md`: reusable design and evaluation framework.
- `tests/test-cases.md`: synthetic scenarios.
- `tests/test-results.md`: actual execution record (currently NOT RUN).

## Related catalogues

- [112 prompt templates across 28 domains](https://github.com/iamTechieAman/karyapilot-skills/blob/main/prompt-library/README.md).
- [112 skill blueprints across 28 domains](https://github.com/iamTechieAman/karyapilot-skills/blob/main/catalog/README.md).

The catalogue entries are templates and blueprints, not 224 deployed products. PromptFoundry does not claim universal runtime support, guaranteed quality or plagiarism certification.

## Validate

From the repository root:

```bash
python3 scripts/validate_repository.py
python3 scripts/test_knowledge_catalog.py
python3 scripts/test_claude_export.py
```

Runtime execution must be documented separately for each named model/client/version.
