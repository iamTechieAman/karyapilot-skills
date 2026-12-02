# TenderLens India — Detailed Workflow

Execute these 6 steps in order for every tender analysis request.

## Step 1: Intake & Document Inventory

1. Catalogue every file or text block provided by the user:
   - Assign a short Document ID (e.g., `DOC-1: Base NIT`, `DOC-2: ATC`, `DOC-3: Corrigendum-01`, `DOC-4: Bidder Profile`).
   - Record filename, format, page count (if known), and date/version.
2. Check readability:
   - If a PDF is image-only (scanned) and no OCR/vision text is readable, stop and inform the user which pages/files are unreadable.
   - If a file is password-protected or corrupted, report the exact filename and ask for an unlocked copy or extracted text.

## Step 2: Corrigendum & Amendment Reconciliation

1. Sort all corrigenda/addenda/pre-bid minutes chronologically by issue date.
2. For each amendment:
   - Identify the target clause/page in the base tender.
   - Record `Original Requirement` → `Amended Requirement`.
   - Note whether the change is a **Relaxation**, **Tightening**, **Date Extension**, or **Contradiction**.
3. If two amendments conflict or an amendment references a non-existent clause, mark the affected requirement `VERIFY` and draft a pre-bid clarification question.

## Step 3: Structured Requirement Extraction

Extract and cite (`Document`, `Page`, `Section/Clause`) for:
1. **Bid Metadata**: Tender/Bid Number, Issuing Authority, Portal (GeM / CPPP / State / PSU), Bid Type (Two-Packet / Single-Packet / BOQ / Custom), Estimated Value, Publish Date, Pre-Bid Date, Submission Deadline, Bid Opening Date, Bid Validity (days).
2. **Financial Outlay & Guarantees**: Tender Fee, EMD Amount & Mode (DD / BG / e-PBG / Online), PBG % & Validity, MSME/Startup Exemption Clauses (including any explicit *non-exemption* for quality/safety/public-procurement-for-make-in-india).
3. **Eligibility / Pre-Qualification Criteria (PQC)**: Legal entity type, years in operation, annual turnover (average vs. minimum each year), net worth / solvency, past experience (number of similar works, value thresholds such as 80%/50%/40% rule), OEM / MAF requirements, MII (Make in India Class-I/II local content) and Land Border sharing compliance.
4. **Technical & Operational Scope**: Key technical specifications, certifications (ISO, BIS, CE, TEC, STQC), delivery timeline, installation/commissioning, SLA/uptime penalties, warranty/AMC/CAMC period.
5. **Mandatory Submission Documents**: Cover-1 (Technical/Fee) vs. Cover-2 (Financial/BOQ) annexures, affidavits, undertakings, CA-certified turnover sheets.

## Step 4: Evidence Mapping & Deterministic Evaluation

For each extracted requirement:
1. Search the Bidder Profile (`DOC-N`) for explicit supporting evidence.
2. Apply [evaluation-rules.md](evaluation-rules.md) to assign one of the 5 allowed statuses: `PASS`, `FAIL`, `NEEDS EVIDENCE`, `VERIFY`, or `NOT APPLICABLE`.
3. Never mark `PASS` based on inference or "likely available" assumptions.

## Step 5: Commercial Risk & Clarification Drafting

1. Scan General Conditions of Contract (GCC), Special Conditions (SCC), and ATC for high-impact risks:
   - Liquidated Damages (LD) caps and weekly penalty rates.
   - Payment terms (e.g., 100% after commissioning vs. milestone-based, long payment cycles).
   - Unilateral quantity variation (+/- 25% or higher) or fall-clause.
   - Severe blacklisting/debarment triggers or forfeiture of EMD/PBG.
2. Draft concise, formal pre-bid clarification questions for every `VERIFY` item, ambiguity, or restrictive OEM/spec clause.

## Step 6: Report & Asset Generation

1. Render the final report following [output-schema.md](output-schema.md).
2. When requested (or when outputting machine-readable artifacts), populate `compliance-matrix-template.csv` and `document-checklist.csv` with matching data.
