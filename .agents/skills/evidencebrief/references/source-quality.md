# EvidenceBrief Source Quality Framework

Source quality is contextual: a primary source is authoritative for what its publisher said or recorded, but may not independently validate the publisher's claims.

## Preferred source order
1. Statutes, regulations, official government notices, regulator databases, standards bodies, official statistics, court or public filings.
2. Original peer-reviewed research, preprints clearly labelled as not peer-reviewed, technical reports with transparent methods, and first-party product documentation.
3. Independent specialist organizations, reputable newsrooms, and expert analysis with named authors and evidence.
4. Industry surveys and vendor-sponsored reports, with sponsorship, sample and methodology disclosed.
5. Community posts, forums, social media, anonymous claims, aggregators, and search snippets as leads—not sole support for consequential claims.

## Source record fields
- `source_id`
- `publisher`
- `title`
- `url`
- `source_type`
- `published_at`
- `updated_at`
- `event_at`
- `accessed_at`
- `jurisdiction`
- `methodology_or_scope`
- `claims_supported`
- `limitations`

## Red flags
- No identifiable author or publisher for a consequential claim.
- No sample size or method for survey statistics.
- Vague terms such as “leading”, “most”, “best”, or “world-first” without a measurable definition.
- Figures repeated across pages with no origin source.
- Press release figures treated as independently audited results.
- An old rule or price presented as current.
- A page that changed after an event without visible version history.
- AI-generated citations or sources that do not contain the claimed fact.

## Confidence assignment
`HIGH` requires suitable direct evidence and, for disputed or high-impact claims, independent corroboration. `MEDIUM` reflects useful but bounded evidence. `LOW` signals weak, indirect or incomplete support. `UNASSESSED` is used when evidence is missing.

Confidence must not be averaged mechanically across sources. Explain the evidence characteristics that drove the label.
