#!/usr/bin/env python3
"""Static configuration tests for every KaryaPilot workspace agent."""
from __future__ import annotations
import re
import unittest
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
AGENT_DIR = ROOT / ".agents" / "agents"
SKILL_ROOT = ROOT / ".agents" / "skills"
ALLOWED_TOOLS = {"read_file", "edit_file", "write_file", "run_command", "search_web", "send_message"}
ALLOWED_MODELS = {"inherit", "flash", "pro"}
ALLOWED_POLICIES = {"off", "auto", "eager", "sandbox"}

def load_agent(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n([\s\S]*?)\n---\n", text)
    if not match:
        raise AssertionError(f"{path.name}: YAML frontmatter missing")
    data = yaml.safe_load(match.group(1))
    if not isinstance(data, dict):
        raise AssertionError(f"{path.name}: frontmatter must be a YAML mapping")
    return data

class AgentCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = sorted(AGENT_DIR.glob("*.md"))

    def test_all_agent_definitions_have_valid_identity_and_role(self):
        self.assertGreaterEqual(len(self.files), 13)
        names = []
        for path in self.files:
            with self.subTest(agent=path.stem):
                data = load_agent(path)
                name = data.get("name")
                description = data.get("description")
                self.assertEqual(name, path.stem)
                self.assertRegex(name or "", r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertIsInstance(description, str)
                self.assertGreater(len(description.strip()), 30)
                names.append(name)
        self.assertEqual(len(names), len(set(names)))

    def test_all_agent_tool_contracts_are_supported(self):
        for path in self.files:
            with self.subTest(agent=path.stem):
                data = load_agent(path)
                tools = data.get("tools", [])
                self.assertIsInstance(tools, list)
                self.assertTrue(set(tools).issubset(ALLOWED_TOOLS), f"{path.name}: unknown tools")
                self.assertIn(data.get("model", "inherit"), ALLOWED_MODELS)
                policy = data.get("commandExecutionPolicy")
                if policy is not None:
                    self.assertIn(policy, ALLOWED_POLICIES)

    def test_all_agents_reference_existing_skills(self):
        for path in self.files:
            with self.subTest(agent=path.stem):
                data = load_agent(path)
                skills = data.get("skills", [])
                self.assertIsInstance(skills, list)
                self.assertGreaterEqual(len(skills), 1, f"{path.name}: map at least one relevant skill")
                for relative in skills:
                    self.assertIsInstance(relative, str)
                    self.assertFalse(relative.startswith(("/", "http://", "https://")))
                    target = (path.parent / relative).resolve()
                    self.assertTrue(target.is_relative_to(SKILL_ROOT.resolve()), f"{path.name}: skill path escapes skill root")
                    self.assertTrue((target / "SKILL.md").is_file(), f"{path.name}: missing SKILL.md for {relative}")

    def test_exactly_one_main_agent_is_declared(self):
        main_agents = [p.name for p in self.files if load_agent(p).get("mainAgent") is True]
        self.assertEqual(len(main_agents), 1)

if __name__ == "__main__":
    unittest.main(verbosity=2)
