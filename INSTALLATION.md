# KaryaPilot Foundry — branch integration notes

The implementation is being staged directly on `feat/karyapilot-foundry-expansion` in the public `iamTechieAman/karyapilot-skills` repository. Review the pull request diff rather than copying an overlay over an existing workspace.

## Local verification

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate_repository.py
python3 scripts/test_quality_tools.py
python3 -m unittest discover -s .agents/skills/invoicebridge-ap/tests -p 'test_*.py'
```

## What is included

- Three development-stage portable Agent Skills: ProofLoop, EvidenceBrief, and InvoiceBridge AP.
- Thirteen optional Antigravity custom agents in `.agents/agents/`; their documented tool allowlists are intentionally narrow.
- Repository-wide validation, safe reproducible ZIP packaging, eight factory tests, nine InvoiceBridge helper tests, and GitHub Actions CI.
- Market research, problem-led roadmap, factory operating system, quality gates, installation, and ethical growth documentation.

## Release safety

ProofLoop and EvidenceBrief behavior tests remain `NOT RUN`; InvoiceBridge skill behavior tests are also `NOT RUN`. Only its deterministic Python helper unit tests have passed. No marketplace listing is published by this branch. Keep the existing proprietary `LICENSE` unchanged unless the owner separately decides otherwise.

Merge the pull request only after reviewing its changes and CI results. Marketplace publication remains a separate action requiring explicit owner approval.
