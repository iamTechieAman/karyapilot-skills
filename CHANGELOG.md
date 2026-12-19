# Changelog

All notable changes to KaryaPilot Labs skills and factory tooling will be documented in this file.

The format is based on Keep a Changelog and this project adheres to Semantic Versioning.

## [Unreleased]

### Added
- ProofLoop v0.1.0: evidence-led AI-agent reliability, prompt-injection, permissions, privacy and failure-mode audit.
- EvidenceBrief v0.1.0: claim-ledger research, source quality, date verification, contradictions and citation audit.
- InvoiceBridge AP v0.1.1: supplier-bound payment matching, line/header arithmetic, overpayment exception and deterministic helper tests.
- SupplyChain Signal v0.1.0: file-based PO/ASN/shipment/receipt reconciliation, split-shipment quantities, milestone freshness and due-order OTIF.
- 13 optional Antigravity workspace specialist agents with explicit tool allowlists and linked skill references.
- Repository-wide static validator, reproducible ZIP packager, SHA-256 output, regression tests, GitHub Actions quality workflow, CodeQL analysis, Dependabot and branch-protection/security documentation.
- GitHub Actions upgraded to Node 24-compatible checkout v7, setup-python v7 and upload-artifact v7.

### Verified on 2026-12-19
- KaryaPilot Skill Quality workflow: SUCCESS on implementation commit `f7a3d5af365e1f85042c93bbb4107652277629d0`. Repository validator checked 5 skill packages and 13 agents with 0 errors and 0 warnings.
- Factory QA: 12 tests PASS. InvoiceBridge AP helper: 19 tests PASS. SupplyChain Signal helper: 20 tests PASS.
- Four new skill ZIPs and SHA-256 manifests passed package checks and were uploaded as `karyapilot-skill-packages` artifact.
- CodeQL workflow: SUCCESS on the same implementation commit. This states the analysis workflow completed successfully; it is not a blanket security certification or a claim that all possible findings are absent.
- ProofLoop and EvidenceBrief behavioral scenarios remain NOT RUN. InvoiceBridge and SupplyChain agent-level behavior and external runtime compatibility remain NOT RUN.
- No marketplace publication was performed. Main-branch protection remains NOT CONFIRMED; see the branch-protection runbook.

## [1.0.0] - 2026-12-02

### Added
- Initialized KaryaPilot Labs Skill Product Factory repository structure, product playbook, portfolio roadmap and automated validator.
- Added TenderLens India v1.0.0 for source-linked Indian government tender bid-readiness workflows.
- Added tender reference specifications, CSV templates, sample report, synthetic QA test cases, market research, listing package, audit reports and release ZIP.
- Recorded owner approval of introductory and standard pricing and listing copy; marketplace listing remains subject to separate publication confirmation.
