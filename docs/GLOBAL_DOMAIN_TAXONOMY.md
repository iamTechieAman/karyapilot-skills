# Global Domain and Technology Taxonomy

KaryaPilot is not limited to one country, one sector, one programming language or one AI vendor. The list below is an open research map for opportunity discovery—not a claim that every category already has a finished or validated skill.

## 1. Technology and digital systems

| Domain | Example workflows to research | Guardrail |
|---|---|---|
| AI, ML and data science | evaluation, dataset quality, retrieval audits, model documentation, reproducibility | No fabricated benchmarks or universal model claims |
| AI agents and automation | tool permissions, agent interoperability, traces, approvals, failure recovery | Human control for sensitive or irreversible actions |
| Software engineering | architecture review, migration, code quality, API contracts, test plans | Never expose secrets or write to production without approval |
| Cloud, platform and DevOps | IaC review, CI/CD evidence, cost anomaly triage, incident handoff | No destructive infrastructure changes without approval |
| SRE and observability | incident timelines, SLO evidence, runbook quality, change-risk review | Read-only by default; no autonomous production remediation |
| Cybersecurity — defensive | asset evidence, configuration reviews, vulnerability triage, control mapping | Authorized defensive scope only |
| Data engineering and databases | lineage, schema drift, data quality, migration validation | No unauthorized data exfiltration or destructive migrations |
| Web, mobile and accessibility | accessibility testing, localization, cross-browser evidence, release checks | Do not claim legal accessibility certification |
| Networking and telecom | configuration comparison, capacity evidence, incident diagnosis | No unauthorized scanning or production reconfiguration |
| Embedded, IoT and robotics | firmware release evidence, device inventory, test protocols | No unsafe actuation or safety-critical control |
| Hardware and semiconductor | lifecycle evidence, BOM reconciliation, test/quality traceability | Qualified engineering review for safety/reliability claims |
| Scientific computing | protocol validation, source tracking, reproducible notebooks | Preserve uncertainty and research integrity |

## 2. Industry and professional workflows

| Field | Example workflows to research | Guardrail |
|---|---|---|
| Finance and accounting | invoice reconciliation, close packs, audit evidence, expense exceptions | No payment execution, tax filing or investment decisions |
| Banking and insurance | claim document completeness, reconciliation, policy clause extraction | No autonomous credit, coverage or fraud decisions |
| Procurement and public sector | RFP/tender analysis, supplier evidence, contract change tracking | Jurisdiction and procurement authority-specific rules |
| Manufacturing | supplier quality, nonconformance, inspection records, maintenance logs | No machine-control or safety certification |
| Logistics and transport | order/shipment exceptions, route document completeness, asset records | Do not invent live location or predictive ETA |
| Construction and infrastructure | submittals, change orders, schedule evidence, inspection records | No structural or engineering sign-off |
| Energy and utilities | work-order evidence, asset inspections, consumption reconciliation | No operational-technology control actions |
| Agriculture and food systems | traceability, input records, farm compliance, quality documentation | Local agronomy and chemical-safety review |
| Mining and natural resources | permit obligations, inspection evidence, supplier records | Environmental and worker-safety expertise required |
| Healthcare administration | referral/claim packet completeness, indexing, operational workflows | No diagnosis, treatment or clinical triage |
| Legal operations | clause comparison, obligation registers, renewals, discovery indexing | No legal opinion or automated legal outcome |
| Education and research | literature verification, rubric alignment, course operations | No fabricated references or high-impact student decisions |
| HR and workforce | onboarding evidence, policy acknowledgements, skill portfolios | No autonomous hiring, firing or employee ranking |
| Retail, e-commerce and hospitality | catalog QA, return exceptions, supplier records, booking handoffs | No fabricated stock, price, consent or booking |
| Media, design and communications | source verification, rights metadata, accessibility, localization | Respect copyright, privacy and consent |
| Real estate and property | lease obligations, maintenance evidence, document checklists | No title guarantee, legal opinion or valuation certification |
| Government, NGOs and humanitarian work | grant evidence, service eligibility packets, outcome records | Protect beneficiary data; no eligibility guarantee |
| Environment and sustainability | emissions evidence, methodology, supplier declarations | State boundaries, factors, assumptions and missing data |

## 3. Geographic and language coverage

- Research users and source systems across North America, Latin America, Europe, Africa, Middle East, South Asia, East Asia, Southeast Asia and Oceania.
- Support locale-aware dates, number formats, currencies, units, time zones, languages and right-to-left content when the target host allows it.
- Separate legal/regulatory/procurement packs by jurisdiction, authority, entity type, version and effective date.
- Prefer official local-language primary sources; record translation uncertainty.
- Never treat a rule from India, the US, the EU or any other jurisdiction as globally applicable.
- Maintain an explicit coverage matrix. A country or language is covered only when relevant source packs and tests exist.

## 4. Technology coverage

The project welcomes skill workflows involving any programming language, runtime, framework, operating system, cloud provider, database, API, hardware stack, data format, developer tool or AI model/provider. Integrations must be modular and optional.

## 5. Opportunity quality filter

A category should enter the build queue only when it has:
- a clearly identified user and repeatable job;
- a real failure mode or meaningful time/cost burden;
- accessible, authorized input evidence;
- a measurable expected outcome;
- a deterministic or auditable core where possible;
- bounded security, privacy and professional risks;
- a feasible validation route with users.

A list of industries is not a substitute for customer research. Build in narrow, testable increments.
