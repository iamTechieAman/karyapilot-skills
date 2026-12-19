# KaryaPilot Labs — Global, Technology-Neutral Portfolio Roadmap

## Vision

Build a free, open, community-maintained library of AI skills that help people complete real work with evidence, safety and human control. The roadmap is worldwide and cross-industry; country-specific content is maintained as separate, versioned regional packs.

## Existing portfolio

| Skill | Scope | Geography | Status / next gate |
|---|---|---|---|
| ProofLoop | AI agent reliability and security design review | Global | Behavioral tests, runtime adapters and red-team review |
| EvidenceBrief | Research and claim verification | Global, multilingual where tested | Citation accuracy and source-coverage evaluation |
| InvoiceBridge AP | Accounts-payable evidence matching | Global core; currency/tax packs must be jurisdiction-specific | Helper edge-case tests and finance review |
| SupplyChain Signal | PO, shipment, supplier and GRN reconciliation | Global core; no live carrier coverage | Helper edge cases, procurement pilot and data governance |
| Agent Interop | Portable skills and runtime compatibility evidence | Global AI ecosystem | Runtime-specific tests; no universal support claim |
| TenderLens India | Indian public procurement analysis | India regional pack | Update official rule sources and keep historical compatibility claims dated |

## Global candidate map

1. **AI and computing:** AI/ML evaluations, agent security, developer workflow, cloud/DevOps, SRE, databases, API testing, cybersecurity defense, data engineering, networking, mobile, embedded, IoT and robotics.
2. **Industry and infrastructure:** manufacturing quality, construction documentation, energy assets, logistics, transport, agriculture, mining, telecom and supply chains.
3. **Professional services:** accounting, finance operations, insurance claims documentation, legal operations, procurement, governance, HR administration and audit evidence.
4. **Human and knowledge services:** healthcare administration, education, scientific research, accessibility, media, design, retail, hospitality, nonprofit and public services.
5. **Climate and sustainability:** emissions evidence, materials traceability, environmental monitoring records and sustainability reporting methods.

See GLOBAL_DOMAIN_TAXONOMY.md for the wider discovery map.

## Prioritization rules

Score candidates on pain frequency, failure consequence, evidence availability, workflow repeatability, measurable outcomes, differentiation, user willingness to pilot, implementation effort, privacy, jurisdiction drift and safety feasibility.

Do not build a generic skill for every category just to fill a table. Each skill needs a user, a workflow, safe sample data, tests, maintenance ownership and evidence.

## Global/regional architecture

- Put universal concepts in the global core.
- Put country, state, sector, regulator or standards-specific rules in separately versioned packs.
- Add publisher, source URL, access date, effective date, applicability and supersession status.
- Keep translations linked to the original source and reviewed for material changes.
- Stop a pack when authoritative sources are missing or the professional-review boundary cannot be made clear.

## Release sequence

1. Stabilize helper edge cases for InvoiceBridge and SupplyChain.
2. Execute ProofLoop and EvidenceBrief behavioral suites in at least one intended runtime.
3. Validate Agent Interop across individually named runtime/version combinations.
4. Run open community review for security, accessibility, privacy, domain accuracy and documentation.
5. Recruit design partners across at least two regions and different organization sizes.
6. Add domain packs only when source freshness and test ownership are defined.

## Release statuses

Use IDEA, DISCOVERY, UNDER DEVELOPMENT, TESTED, READY FOR REVIEW, READY TO PUBLISH, PUBLISHED and MAINTENANCE. Tests must be executed before they are marked PASS. Publication only means the destination confirms it.
