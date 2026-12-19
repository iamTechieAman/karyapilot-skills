# Installation and use

All KaryaPilot skills are free and open source under the repository MIT License.

## Choose a skill

Browse .agents/skills/, then read the selected package's SKILL.md and README. Check prerequisites, data requirements, supported host capabilities, and test status before using it with real work.

## Manual installation

Copy the complete skill directory—not only SKILL.md—into the skills directory supported by your AI agent. The exact discovery path and restart/reload behavior vary by host. Consult the host's current official documentation.

For an Agent Skills-compatible host, preserve this structure:

    <your-agent-workspace>/
      .agents/
        skills/
          <skill-name>/
            SKILL.md
            references/
            assets/
            tests/

If the host uses a different folder or manifest, use its adapter instructions in docs/AI_RUNTIME_COMPATIBILITY.md. Do not assume copying a folder is enough for every client.

## Claude Code project setup

KaryaPilot keeps canonical source under `.agents/`. To generate project-local Claude Code skill and specialist-agent files:

    python3 -m pip install -r requirements-dev.txt
    python3 scripts/export_claude_code.py --check
    python3 scripts/export_claude_code.py --install

The exporter creates `.claude/skills/` for all portable skills and `.claude/agents/` for all 13 specialist definitions. It refuses to overwrite differing local files unless `--force` is supplied. Review local changes before using `--force`.

This is a static format export, not proof of live Claude Code behaviour. Follow [Claude Skills Guide](docs/CLAUDE_SKILLS_GUIDE.md) and record runtime/version-specific tests before claiming compatibility.

## Local setup for deterministic helpers

The helper scripts do not require model API keys, network access, or a cloud service.

    python3 --version
    python3 -m pip install -r requirements-dev.txt
    python3 scripts/validate_repository.py
    python3 scripts/test_quality_tools.py
    python3 -m unittest discover -s .agents/skills/invoicebridge-ap/tests -p "test_*.py"
    python3 -m unittest discover -s .agents/skills/supplychain-signal/tests -p "test_*.py"

Individual helpers accept normalized local JSON. See each skill's README and sample input.

## Build free ZIP packages

    python3 scripts/package_skill.py .agents/skills/proofloop-agent-auditor --out dist
    python3 scripts/package_skill.py .agents/skills/evidencebrief --out dist
    python3 scripts/package_skill.py .agents/skills/invoicebridge-ap --out dist
    python3 scripts/package_skill.py .agents/skills/supplychain-signal --out dist
    python3 scripts/package_skill.py .agents/skills/tenderlens-india --out dist
    python3 scripts/package_skill.py .agents/skills/agent-interop --out dist

ZIP packages include SHA-256 checksum files. Distribution is free. No purchase, subscription, sponsorship or per-install payment is required.

## Costs outside this repository

Your AI provider may charge for model/API usage, and third-party hosting, compute, storage, or software may have their own costs. These costs are set by those providers and are not payments to KaryaPilot.

## Compatibility warning

The Agent Skills format is the portable baseline, not proof of equivalent support across every model, provider, runtime or feature. Read each package's compatibility notes and the central AI Runtime Compatibility matrix. Use synthetic data until the intended host, provider and workflow have been tested.
