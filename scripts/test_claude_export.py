#!/usr/bin/env python3
"""Static tests for Claude Code export. No Claude runtime is launched."""
from __future__ import annotations
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("claude_export", ROOT / "scripts" / "export_claude_code.py")
exporter = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(exporter)

class ClaudeExportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.outputs = exporter.build_export(ROOT)

    def test_all_canonical_skills_are_exported(self):
        actual = {
            Path(path).parts[2] for path in self.outputs
            if path.startswith(".claude/skills/") and path.endswith("/SKILL.md")
        }
        expected = {p.name for p in (ROOT / ".agents" / "skills").iterdir() if p.is_dir() and not p.name.startswith(".")}
        self.assertEqual(actual, expected)
        self.assertGreaterEqual(len(actual), 7)

    def test_all_workspace_agents_are_exported(self):
        actual = [p for p in self.outputs if p.startswith(".claude/agents/") and p.endswith(".md")]
        expected = list((ROOT / ".agents" / "agents").glob("*.md"))
        self.assertEqual(len(actual), len(expected))
        self.assertGreaterEqual(len(actual), 13)

    def test_agent_frontmatter_has_only_portable_mapped_tools(self):
        for path, content in self.outputs.items():
            if not path.startswith(".claude/agents/"):
                continue
            parts = content.decode("utf-8").split("---", 2)
            self.assertEqual(len(parts), 3)
            meta = yaml.safe_load(parts[1])
            self.assertEqual(meta["name"], Path(path).stem)
            self.assertTrue(meta["description"])
            self.assertTrue(set(meta["tools"]).issubset(exporter.VALID_TOOLS))
            self.assertTrue(meta["skills"])

    def test_manifest_says_static_only(self):
        manifest = json.loads(self.outputs[".claude/karyapilot-export-manifest.json"])
        self.assertEqual(manifest["status"], "STATIC_EXPORT_ONLY_NOT_LIVE_TESTED")

    def test_export_plan_is_repeatable(self):
        self.assertEqual(self.outputs, exporter.build_export(ROOT))

    def test_existing_custom_files_are_not_overwritten_without_force(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            destination = target / ".claude" / "agents" / "karyapilot-orchestrator.md"
            destination.parent.mkdir(parents=True)
            destination.write_text("locally customised agent", encoding="utf-8")
            with self.assertRaises(exporter.ExportError):
                exporter.install(self.outputs, target, force=False)

if __name__ == "__main__":
    unittest.main(verbosity=2)
