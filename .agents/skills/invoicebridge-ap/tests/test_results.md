# InvoiceBridge AP Test Results — v0.1.0

**Status:** NOT RUN (behavioral skill evaluation).  
The deterministic helper's local unit tests are executed separately and do not prove the AI agent's document extraction, source interpretation, or approval behavior.

| Test scope | Status | Evidence |
|---|---|---|
| 9 deterministic helper unit tests | PASS | `python3 -m unittest discover -s .agents/skills/invoicebridge-ap/tests -p 'test_*.py'` — 9 tests passed locally on 2026-12-19 using synthetic sample data. |
| IB-01 to IB-18 skill behavior | NOT RUN | Execute in each supported runtime and record runtime/model/date/fixture/output before changing status. |
| Cross-runtime compatibility | NOT RUN | No external agent host was executed in this build. |
