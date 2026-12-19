#!/usr/bin/env python3
"""Deterministic tests for the KaryaPilot repository QA and packaging tools."""
from __future__ import annotations
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path

HERE=Path(__file__).resolve().parent

def load_module(name:str,path:Path):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module

validator=load_module("validator",HERE/"validate_repository.py")
packager=load_module("packager",HERE/"package_skill.py")

class FactoryValidatorTests(unittest.TestCase):
    def test_valid_frontmatter(self):
        text="---\nname: sample-skill\ndescription: A sufficiently long description for this sample skill.\n---\n## Purpose\n"
        frontmatter,body=validator.parse_frontmatter(text)
        self.assertEqual(frontmatter["name"],"sample-skill")
        self.assertIn("## Purpose",body)
    def test_missing_frontmatter_rejected(self):
        with self.assertRaises(ValueError): validator.parse_frontmatter("# no frontmatter")
    def test_mismatched_directory_name(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root=Path(temp_dir); folder=root/"wrong-name"; folder.mkdir()
            headings="\n".join(validator.REQUIRED)
            (folder/"SKILL.md").write_text("---\nname: other-name\ndescription: a long enough skill description that explains intended use.\n---\n"+headings,encoding="utf-8")
            errors,_=validator.validate_skill(folder)
            self.assertTrue(any("does not match folder" in e for e in errors))
    def test_broken_relative_link_detected(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root=Path(temp_dir); folder=root/"link-test"; folder.mkdir()
            body="\n".join(validator.REQUIRED)+"\n[missing](nope.md)"
            (folder/"SKILL.md").write_text("---\nname: link-test\ndescription: a long enough skill description that explains intended use.\n---\n"+body,encoding="utf-8")
            errors,_=validator.validate_skill(folder)
            self.assertTrue(any("broken link" in e for e in errors))
    def test_agent_unknown_tool_rejected(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root=Path(temp_dir); folder=root/".agents"/"agents"; folder.mkdir(parents=True)
            (folder/"unsafe.md").write_text("---\nname: unsafe\ndescription: Test agent.\ntools:\n  - run_shell\n---\nPrompt.\n",encoding="utf-8")
            errors=validator.validate_agents(root)
            self.assertTrue(any("unknown/unreviewed tools" in e for e in errors))

class FactoryPackagingTests(unittest.TestCase):
    def _make_skill(self,root:Path)->Path:
        skill=root/"sample-skill"; (skill/"references").mkdir(parents=True)
        (skill/"SKILL.md").write_text("---\nname: sample-skill\ndescription: Sample skill for packaging tests.\n---\n",encoding="utf-8")
        (skill/"references"/"rules.md").write_text("Synthetic rules.\n",encoding="utf-8")
        return skill
    def test_package_is_reproducible_across_mtime_changes(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root=Path(temp_dir); skill=self._make_skill(root); out=root/"dist"
            first,first_hash=packager.package(skill,out)
            os.utime(skill/"SKILL.md",(1_700_000_000,1_700_000_000))
            second,second_hash=packager.package(skill,out)
            self.assertEqual(first_hash,second_hash)
            self.assertEqual(first.read_bytes(),second.read_bytes())
    def test_package_rejects_symlinks(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root=Path(temp_dir); skill=self._make_skill(root)
            outside=root/"outside.txt"; outside.write_text("not part of skill",encoding="utf-8")
            (skill/"leak.txt").symlink_to(outside)
            with self.assertRaises(SystemExit): packager.package(skill,root/"dist")
    def test_package_contains_skill_root_and_passes_integrity(self):
        import zipfile
        with tempfile.TemporaryDirectory() as temp_dir:
            root=Path(temp_dir); skill=self._make_skill(root)
            zip_path,_=packager.package(skill,root/"dist")
            with zipfile.ZipFile(zip_path) as archive:
                self.assertIn("sample-skill/SKILL.md",archive.namelist())
                self.assertIsNone(archive.testzip())

if __name__=="__main__":
    unittest.main(verbosity=2)
