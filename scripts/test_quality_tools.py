#!/usr/bin/env python3
"""Deterministic tests for repository validation and safe reproducible packaging."""
from __future__ import annotations
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent

def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module

validator = load_module("validator", HERE / "validate_repository.py")
packager = load_module("packager", HERE / "package_skill.py")

class FactoryValidatorTests(unittest.TestCase):
    def test_valid_frontmatter(self):
        text = "---\nname: sample-skill\ndescription: A sufficiently long description for this sample skill.\n---\n## Purpose\n"
        frontmatter, body = validator.parse_frontmatter(text)
        self.assertEqual(frontmatter["name"], "sample-skill")
        self.assertIn("## Purpose", body)

    def test_missing_frontmatter_rejected(self):
        with self.assertRaises(ValueError):
            validator.parse_frontmatter("# no frontmatter")

    def test_mismatched_directory_name(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir) / "wrong-name"
            folder.mkdir()
            headings = "\n".join(validator.REQUIRED)
            (folder / "SKILL.md").write_text("---\nname: other-name\ndescription: a long enough skill description that explains intended use.\n---\n" + headings, encoding="utf-8")
            errors, _ = validator.validate_skill(folder)
            self.assertTrue(any("skill name does not match directory" in error for error in errors))

    def test_broken_relative_link_detected(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir) / "link-test"
            folder.mkdir()
            body = "\n".join(validator.REQUIRED) + "\n[missing](nope.md)"
            (folder / "SKILL.md").write_text("---\nname: link-test\ndescription: a long enough skill description that explains intended use.\n---\n" + body, encoding="utf-8")
            errors, _ = validator.validate_skill(folder)
            self.assertTrue(any("broken relative link" in error for error in errors))

    def test_backticked_legacy_test_ids_are_counted(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir) / "legacy-skill"
            (folder / "tests").mkdir(parents=True)
            headings = "\n".join(validator.REQUIRED)
            skill_text = "---\nname: legacy-skill\ndescription: a sufficiently long description for the legacy fixture.\n---\n" + headings
            (folder / "SKILL.md").write_text(skill_text, encoding="utf-8")
            tick = chr(96)
            rows = "\n".join("| " + tick + f"TC-{i:02d}" + tick + " | synthetic legacy case | expected result |" for i in range(1, 11))
            (folder / "tests" / "test-cases.md").write_text(rows, encoding="utf-8")
            errors, warnings = validator.validate_skill(folder)
            self.assertEqual(errors, [])
            self.assertFalse(any("fewer than 8" in warning for warning in warnings))

    def test_agent_unknown_tool_rejected(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            agent_dir = Path(temp_dir) / ".agents" / "agents"
            agent_dir.mkdir(parents=True)
            (agent_dir / "unsafe.md").write_text("---\nname: unsafe\ndescription: Test agent.\nmainAgent: true\ntools:\n  - run_shell\n---\nPrompt.\n", encoding="utf-8")
            errors = validator.validate_agents(Path(temp_dir))
            self.assertTrue(any("unknown tools" in error for error in errors))

    def test_exactly_one_main_agent_required(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            agent_dir = Path(temp_dir) / ".agents" / "agents"
            agent_dir.mkdir(parents=True)
            (agent_dir / "one.md").write_text("---\nname: one\ndescription: One\nmainAgent: true\n---\n", encoding="utf-8")
            (agent_dir / "two.md").write_text("---\nname: two\ndescription: Two\nmainAgent: true\n---\n", encoding="utf-8")
            errors = validator.validate_agents(Path(temp_dir))
            self.assertTrue(any("exactly one agent" in error for error in errors))

    def test_root_secret_scan_detects_github_token(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "README.md").write_text("fake token: " + "ghp_" + ("A" * 40), encoding="utf-8")
            errors = validator.scan_repository_secrets(root)
            self.assertTrue(any("GitHub token" in error for error in errors))

    def test_sensitive_env_file_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / ".env").write_text("API_KEY=placeholder", encoding="utf-8")
            errors = validator.scan_repository_secrets(root)
            self.assertTrue(any("sensitive file" in error for error in errors))

class FactoryPackagingTests(unittest.TestCase):
    def _make_skill(self, root):
        skill = root / "sample-skill"
        (skill / "references").mkdir(parents=True)
        (skill / "SKILL.md").write_text("---\nname: sample-skill\ndescription: Sample skill for packaging tests.\n---\n", encoding="utf-8")
        (skill / "references" / "rules.md").write_text("Synthetic rules.\n", encoding="utf-8")
        return skill

    def test_package_is_reproducible_across_mtime_changes(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            skill = self._make_skill(root)
            out = root / "dist"
            first, first_hash = packager.package(skill, out)
            os.utime(skill / "SKILL.md", (1_700_000_000, 1_700_000_000))
            second, second_hash = packager.package(skill, out)
            self.assertEqual(first_hash, second_hash)
            self.assertEqual(first.read_bytes(), second.read_bytes())

    def test_package_rejects_symlinks(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            skill = self._make_skill(root)
            outside = root / "outside.txt"
            outside.write_text("not part of skill", encoding="utf-8")
            (skill / "leak.txt").symlink_to(outside)
            with self.assertRaises(SystemExit):
                packager.package(skill, root / "dist")

    def test_package_contains_skill_root_and_passes_integrity(self):
        import zipfile
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            skill = self._make_skill(root)
            zip_path, _ = packager.package(skill, root / "dist")
            with zipfile.ZipFile(zip_path) as archive:
                self.assertIn("sample-skill/SKILL.md", archive.namelist())
                self.assertIsNone(archive.testzip())

    def test_package_rejects_symlink_directories(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            skill = self._make_skill(root)
            outside = root / "outside"
            outside.mkdir()
            (outside / "secret.txt").write_text("synthetic", encoding="utf-8")
            (skill / "linked-dir").symlink_to(outside, target_is_directory=True)
            with self.assertRaises(SystemExit):
                packager.package(skill, root / "dist")

    def test_package_rejects_output_inside_skill(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            skill = self._make_skill(root)
            with self.assertRaises(SystemExit):
                packager.package(skill, skill / "dist")

    def test_repository_secret_scan_rejects_nested_env_but_allows_example(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / ".env.example").write_text("API_KEY=replace-me", encoding="utf-8")
            (root / "nested").mkdir()
            (root / "nested" / ".env.development.local").write_text("DATABASE_URL=placeholder", encoding="utf-8")
            errors = validator.scan_repository_secrets(root)
            self.assertTrue(any("sensitive file" in error for error in errors))
            self.assertFalse(any(".env.example" in error for error in errors))

    def test_skill_validator_rejects_links_that_escape_skill_root(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            skill = self._make_skill(root)
            outside = root / "outside.md"
            outside.write_text("synthetic", encoding="utf-8")
            (skill / "README.md").write_text("[escape](../outside.md)", encoding="utf-8")
            errors, warnings = validator.validate_skill(skill)
            self.assertTrue(any("escapes skill directory" in error for error in errors))

if __name__ == "__main__":
    unittest.main(verbosity=2)
