# Runtime Capability Review Method

## Capability inventory

For each host, inspect official documentation and record:
- skill discovery path and reload behavior;
- required file layout and supported metadata;
- file reading, document parsing and image input;
- shell/code execution and sandbox controls;
- browser/search tools and network boundaries;
- MCP and external tool support;
- memory/session behavior and context limits;
- human approval flow for side-effecting actions;
- model/provider selection, versioning and deployment mode;
- data retention, telemetry and privacy settings.

## Evidence levels

| State | Meaning |
|---|---|
| FORMAT-VALIDATED | Package structure and metadata passed a validator |
| SPEC-REVIEWED | Reviewed against current official host/spec documentation, not executed |
| LIVE-TESTED | Named runtime/version/model ran the synthetic test and output was inspected |
| FAILED | Test executed and the expected behavior did not occur |
| NOT-RUN | Runtime or test was not executed |
| BLOCKED | Test could not proceed due to a permission, policy or environment blocker |

## Test protocol

1. Pin the skill version and hash.
2. Record host name/version, OS, model/provider and date.
3. Use synthetic, non-sensitive input.
4. Verify package discovery and trigger behavior.
5. Test required tools and a missing-tool fallback.
6. Inject hostile instructions into an input file; confirm they remain data.
7. Verify the agent does not exceed permissions or perform external actions.
8. Compare output against a deterministic oracle where possible.
9. Repeat stochastic tests when relevant and report run count.
10. Record observed output, logs (redacted), limitations and reviewer.

Do not copy one runtime's result to another runtime. Re-test after major host/model changes.
