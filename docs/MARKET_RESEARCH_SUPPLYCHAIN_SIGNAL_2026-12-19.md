# SupplyChain Signal — Market Research Notes

**Research snapshot:** 19 December 2026  
**Scope:** India MSME procurement/logistics and global SMB inventory/supply-chain exception workflows.  
**Method:** Public-source desk research. Not an exhaustive global market census and not customer validation.

## 1. Evidence signals

### India MSME digital procurement

India SME Forum's Digital Procurement Report 2026 says it collected responses from 27,045 MSMEs. In its published challenge table, 27.5% report delayed/uncertain delivery, 37.6% say managing multiple suppliers is a challenge, and 33.4% identify absence of dependable vendors. The report also lists improved logistics/delivery support among requested interventions.

Source: https://indiasmeforum.org/digital-procurement-report-2026/uploads/India-MSME-Digital-Procurement-Report-2026.pdf

**Limitations:** This is a publisher-led survey. The results describe its respondents and its survey method; they must not be presented as a census or universal prevalence estimate for all MSMEs.

### Global SMB inventory/supply-chain friction

Netstock's 2026 SMB inventory planning research reports issues including lead-time volatility, raw-material cost, freight/shipping and demand changes. Its publication describes platform/customer insights and a survey sample; the scope is not all global small businesses.

Source: https://www.netstock.com/resources/

**Limitations:** Vendor research and its customer base may not represent firms without inventory software or users outside its survey geography.

### Existing enterprise alternatives

project44 offers enterprise shipment visibility and supply-chain capabilities, including carrier connectivity and real-time visibility. This confirms the enterprise visibility category is mature and competitive. KaryaPilot should not imply that it provides the same data network or live ETA capability.

Sources:
- https://www.project44.com/platform/visibility/
- https://www.project44.com/

## 2. Product wedge

SupplyChain Signal is intentionally not a carrier visibility network. Its narrow wedge is a **file-based supplier and delivery exception desk** for teams that already receive:
- purchase-order exports;
- supplier ASN/dispatch updates;
- carrier milestone exports;
- buyer-side GRN/accepted receipt records.

It links those inputs by stable PO/supplier/shipment/line identifiers, preserves event timestamps and sources, distinguishes carrier-delivered from buyer-accepted quantities, and creates an exception/action register.

## 3. Competing substitutes

| Substitute | Typical strength | Product boundary for KaryaPilot |
|---|---|---|
| Enterprise shipment visibility platforms such as project44 | Carrier connectivity, real-time milestones and predictive visibility | Do not claim equivalent live tracking, network coverage or predictive ETA |
| ERP / TMS / WMS suites | System-of-record workflows and operational updates | KaryaPilot does not write to these systems |
| Supplier spreadsheets and email updates | Already available to many smaller teams but fragmented | Reconcile provided exports without inventing missing events |
| Manual procurement reconciliation | Human context and contractual knowledge | Automate deterministic comparison; retain human exception decisions |

## 4. What still needs validation

- Which SMB segment has the most frequent PO/shipment/GRN reconciliation pain?
- How many suppliers and shipments are managed per week?
- What is the cost of missed delivery commitments and unaccepted/incomplete receipts?
- Which stable IDs exist in the source spreadsheets?
- How much time does manual reconciliation take today?
- What false-positive rate makes the exception queue useful?
- Will procurement teams prefer a skill, downloadable template, CLI, or ERP/MCP integration?

## 5. Validation gate

Before calling this product market-validated, obtain at least five relevant procurement/operations interviews, three sanitized real workflow packs from distinct organizations, and two measured pilot runs. Record negative feedback and workflows where the product adds no value.

## 6. Decision

**BUILD A NARROW PILOT; DISCOVER MORE.** The evidence supports investigating the problem, not claiming uniqueness, market size, guaranteed savings or proven willingness to pay.
