# Archived Security and Compatibility Review — TenderLens India v1.0.0

**Historical audit date:** 2 December 2026  
**Current status:** Historical evidence only; not a current security certification.

## Historical security review
- The 2 December 2026 audit recorded a scan of the then-current TenderLens skill files for common token/private-key patterns.
- It recorded no hidden network request or telemetry in the then-reviewed skill code.
- The synthetic fixtures were described as fictional.
- This was a limited static and workflow review, not a penetration test or formal security assessment.

## Historical runtime evidence

| Runtime | Evidence |
|---|---|
| Google Antigravity agy 1.4.2 | Two historical synthetic subagent runs recorded on 2 December 2026 |
| Claude Code | Not live-tested |
| Cursor | Not live-tested |
| OpenAI Codex | Not live-tested |
| ChatGPT | Not live-tested |

## Current requirements

- Use the current repository LICENSE (MIT), not a historical package notice.
- Re-run current CI and code scanning for the exact commit.
- Execute skill-level behavior tests in each runtime being advertised.
- Use synthetic/consented data and least-privilege tools.
- Review source documents for prompt injection and confidential data.
- Do not claim “secure”, certified or universally compatible from this historical document.
