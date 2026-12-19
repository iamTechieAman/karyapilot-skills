# KaryaPilot Product Factory — Quality Gates

Every skill is a versioned product with an explicit status. The factory does not publish automatically.

## Stage gates

| Gate | Required evidence | Release blocker |
|---|---|---|
| Problem | Persona, buyer, trigger, current workflow, failure consequence, validation plan | Problem is generic or no identifiable user |
| Market | At least 3 substitutes reviewed, source dates, geography, price evidence or "not public", counter-evidence | Unsupported market-size/novelty claims |
| Design | Inputs/outputs, deterministic rules, data classification, human approvals, fallback, out-of-scope | Unbounded autonomy or hidden data flow |
| Build | Valid Agent Skill package, progressive disclosure, examples and reusable assets | Broken core workflow or unclear activation triggers |
| Static QA | Repo validator, links, secret scan, package extraction and CI | Any validation error or detected secret |
| Behavioral QA | Positive, negative, edge, malformed, adversarial, tool-failure and regression cases | Core failure or unmitigated Critical/High issue |
| Independent review | Security, data governance, domain, accessibility, docs and product review as applicable | Reviewer conflict or unaddressed blocker |
| Release | Version, changelog, checksum, listing, honest compatibility matrix, demo and limitations | Claims exceed evidence or licensing unclear |
| Adoption | Installs/downloads where available, activation, task success, repeat use, support burden, refunds/complaints | Vanity metrics only or undisclosed user-data collection |

## Required evidence for every behavioral test

Record test ID, fixture hash, runtime and version, model/provider (if known), date, input, expected result, observed result, run ID if available, and final status. Allowed statuses: `PASS`, `FAIL`, `NOT RUN`, `BLOCKED`.

A test-case document is not test execution. Static validation is not behavioral reliability evidence. Schema compatibility is not a live compatibility result.

## Release status definitions

- `DRAFT`: idea/product spec only.
- `UNDER DEVELOPMENT`: implementation is in progress.
- `TESTED`: all required tests for the declared scope have been executed; outstanding limitations listed.
- `READY FOR REVIEW`: independent reviews complete; no known critical/high blockers.
- `READY TO PUBLISH`: owner has approved the release package and publication target.
- `PUBLISHED`: marketplace/release destination confirms publication.

## Default red lines

- No real secrets, customer files, or personal data in public fixtures.
- No unsanctioned actions with financial, legal, health, employment, or safety consequences.
- No claims of "100% accurate", "hallucination-free", "first in the world", or "guaranteed viral".
- No fake stars, install counts, reviews, benchmark results, or endorsements.
- No open-source label unless the license actually grants open-source rights.
