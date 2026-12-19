# EvidenceBrief Research Protocol

## 1. Scope register
Record:
- Research question and intended decision.
- Subject definition and exclusions.
- Geography/jurisdiction.
- As-of date and historical range.
- Required output granularity.
- Assumptions and unresolved ambiguities.

## 2. Atomic claim decomposition
Break compound sentences into individually verifiable claims. Separate:
- descriptive claims (what happened / what exists);
- quantitative claims (how many / how much);
- causal claims (why it happened);
- forecast claims (what may happen);
- normative or interpretive claims (what should be done / what it means).

Do not treat evidence for a descriptive association as proof of causation. For forecasts, report the source's forecast as a forecast, not an established fact.

## 3. Search sequence
For each material subquestion:
1. Search official / primary sources first.
2. Search independent specialist sources for corroboration and context.
3. Search counter-evidence and alternative explanations.
4. Inspect source methodology, sample, geography, time period, and definitions.
5. Prefer the latest relevant revision for current claims; retain older versions when explaining change over time.

## 4. Date discipline
Capture separately:
- `published_at`: when the source was published;
- `updated_at`: when the source was materially updated;
- `event_at`: when the described event occurred;
- `effective_from` / `effective_to`: when a rule, price, or specification applies;
- `accessed_at`: when the research agent inspected the source.

Never use a page's crawl date as its publication date. If dates cannot be resolved, say so.

## 5. Evidence comparison
For every material claim:
- Find the exact passage, table, dataset, or official record.
- Confirm it matches the scope and definition in the claim.
- Note denominator, units, currency, base year, geography, and population for statistics.
- Check whether figures are survey responses, observed telemetry, modeled estimates, or vendor-reported claims.
- Look for omitted caveats and counter-evidence.

## 6. Contradictions
Do not average incompatible values. Explain differences in:
- reporting date;
- sample/population;
- method or data source;
- definition/measurement;
- jurisdiction;
- revised vs initial release.

If the contradiction cannot be resolved, report it as unresolved and lower confidence.

## 7. Synthesis and citation QA
- Put citations directly next to claims.
- Support every material number, date, and non-obvious factual statement.
- Avoid citation dumping at paragraph ends when claims have different sources.
- Do not claim sources support a stronger statement than they actually show.
- Distinguish fact, vendor statement, analyst interpretation, hypothesis, and recommendation.
- Make the answer understandable without requiring the reader to open every source.

## 8. Stop conditions
Stop or narrow scope when:
- the requested action requires professional sign-off;
- essential sources are inaccessible;
- the task relies on private data not supplied or not authorized;
- the evidence is too weak for a responsible conclusion.

In these cases, provide the supported portion and a clear list of missing evidence.
