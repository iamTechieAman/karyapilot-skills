# TenderLens India — Sample Bid-Readiness Report (Synthetic Data)

> **Note**: This sample report uses **synthetic, fictional data** created strictly for demonstration purposes.

- **Product**: TenderLens India v1.0.0 (KaryaPilot Labs)
- **Analysis Date**: 2026-12-02
- **Documents Analysed**:
  - `DOC-1`: `synthetic-gem-tender.md` (Unpaginated / Text, Base Bid)
  - `DOC-2`: `synthetic-corrigendum-01.md` (Unpaginated / Text, Corrigendum 01)
  - `DOC-3`: `synthetic-msme-profile.md` (Unpaginated / Text, Bidder Profile)
- **Overall Bid-Readiness**: `CONDITIONAL GO`
- **Disclaimer**: This report is an automated decision-support analysis based solely on user-supplied documents. It does not constitute legal, chartered accountancy, or official procurement advice, and does not guarantee tender eligibility or bid award.

---

## 1. Tender Snapshot & Financial Outlay

| Field | Value | Source Citation |
| :--- | :--- | :--- |
| **Bid / Tender ID** | `GEM/2026/B/9001234` (Synthetic) | `DOC-1`, Header |
| **Issuing Authority** | Directorate of Technical Education (Synthetic State Dept) | `DOC-1`, Section 1 |
| **Portal** | GeM (Government e-Marketplace) | `DOC-1`, Header |
| **Estimated Value** | INR 60,00,000 (INR 60 Lakhs) | `DOC-1`, Section 1 |
| **Bid Submission Deadline** | 2026-12-18, 17:00 IST (extended from 2026-12-10) | `DOC-2`, Item 1 |
| **EMD Amount** | INR 1,20,000 (2%); Tender permits MSE exemption (Micro & Small Enterprises) — bidder NIC eligibility unverified | `DOC-1`, Section 2 |
| **PBG Requirement** | 5% of contract value, valid for 60 days beyond warranty | `DOC-1`, Section 2 |
| **Bid Validity** | 180 days from bid opening | `DOC-1`, Section 1 |

---

## 2. Corrigendum Change Log

| Corrigendum | Target Clause | Original Term | Amended Term | Impact |
| :--- | :--- | :--- | :--- | :--- |
| `DOC-2` (2026-12-01) | Bid Deadline | 2026-12-10 17:00 IST | 2026-12-18 17:00 IST | Date Extension |
| `DOC-2` (2026-12-01) | Clause 3.2 (Experience) | 3 years prior supply of IT/AV equipment | 2 years prior supply of IT/AV equipment | Relaxation |

---

## 3. Clause-Wise Compliance Matrix

| Req ID | Source Doc | Page | Section / Clause | Extracted Requirement | Supporting Evidence | Assessment | Uncertainty / Missing Info |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `REQ-01` | `DOC-1` | Text | Section 2 (EMD) | EMD INR 1,20,000; MSE exemption allowed | `DOC-3`: Valid Udyam Micro Enterprise (NIC 4651) | `VERIFY` | Verify Udyam NIC 4651 aligns with GeM bid category at upload |
| `REQ-02` | `DOC-1` | Text | Clause 3.1 | Min. Avg. Annual Turnover INR 30 Lakhs (last 3 FYs) | `DOC-3`: Avg. INR 42 Lakhs across FY23-24, FY24-25, FY25-26 | `PASS` | Ensure CA certificate carries valid UDIN |
| `REQ-03` | `DOC-2` | Text | Item 2 (amends Clause 3.2) | Min. 2 years supply & installation experience of IT/AV equipment + 1 order ≥ INR 24L | `DOC-3`: 2.5 years IT/AV supply; 1 CRAC order of INR 26L | `NEEDS EVIDENCE` | Profile states "supply" only; lacks explicit proof of **installation** scope |
| `REQ-04` | `DOC-1` | Text | Clause 4.1 | Tender-specific OEM MAF required | `DOC-3`: Generic distributor letter only | `NEEDS EVIDENCE` | Must obtain bid-specific MAF naming `GEM/2026/B/9001234` |
| `REQ-05` | `DOC-1` | Text | Clause 5.3 vs Sec 1 | Delivery period: Sec 1 says 45 days; Clause 5.3 says 21 days | Conflicting terms in base document | `VERIFY` | Seek buyer clarification before bidding |
| `REQ-06` | `DOC-1` | Text | Section 2 (PBG) | 5% PBG, valid 60 days beyond 3-year warranty | Submission timing not specified in `DOC-1` | `VERIFY` | Submission timing unspecified (bid-stage vs. post-award); seek pre-bid clarification (`Q2`) |

---

## 4. Commercial & Delivery Risk Register

| Risk ID | Citation | Category | Severity | Clause Summary | Mitigation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `RISK-01` | `DOC-1`, Clause 5.3 | SLA / Delivery | **High** | 21-day delivery penalty risk if Clause 5.3 overrides 45-day table | Submit pre-bid clarification (`Q1`) |
| `RISK-02` | `DOC-1`, Clause 6.1 | Payment | **Medium** | 100% payment after installation & 30-day UAT sign-off | Factor working capital for 45–60 day receivable cycle |

---

## 5. Pre-Bid Clarification Questions

1. **Q1 (`DOC-1`, Section 1 vs Clause 5.3)**: Section 1 specifies a 45-day delivery period, whereas ATC Clause 5.3 states 21 days from PO date. Kindly confirm that 45 days from contract placement governs delivery.
2. **Q2 (`DOC-1`, Section 2 — PBG)**: Section 2 specifies a 5% Performance Bank Guarantee valid for 60 days beyond the 3-year warranty without stating submission timing. Kindly confirm whether the PBG is due only post-award (after LOA/contract placement) and is not required at bid submission.
