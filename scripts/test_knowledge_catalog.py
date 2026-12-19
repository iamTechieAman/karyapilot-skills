#!/usr/bin/env python3
"""Integrity and originality-hygiene tests for the fieldwise prompt/skill catalogs."""
from __future__ import annotations
import json
import re
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROMPTS = json.loads((ROOT / "prompt-library" / "prompts.json").read_text(encoding="utf-8"))
BLUEPRINTS = json.loads((ROOT / "catalog" / "skill-blueprints.json").read_text(encoding="utf-8"))

class KnowledgeCatalogTests(unittest.TestCase):
    def test_prompt_library_has_at_least_100_entries(self):
        self.assertGreaterEqual(len(PROMPTS["entries"]), 100)
        self.assertEqual(PROMPTS["count"], len(PROMPTS["entries"]))

    def test_skill_registry_has_at_least_100_blueprints(self):
        self.assertGreaterEqual(len(BLUEPRINTS["entries"]), 100)
        self.assertEqual(BLUEPRINTS["count"], len(BLUEPRINTS["entries"]))

    def test_prompt_ids_are_unique(self):
        ids = [x["id"] for x in PROMPTS["entries"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_blueprint_ids_are_unique(self):
        ids = [x["id"] for x in BLUEPRINTS["entries"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_prompt_text_is_not_duplicated(self):
        texts = [" ".join(x["prompt"].lower().split()) for x in PROMPTS["entries"]]
        self.assertEqual(len(texts), len(set(texts)))

    def test_every_prompt_has_required_metadata_and_guardrails(self):
        required = {"id", "domain", "title", "purpose", "when_to_use", "prompt", "originality", "runtime_status"}
        for item in PROMPTS["entries"]:
            with self.subTest(prompt=item.get("id")):
                self.assertTrue(required.issubset(item))
                self.assertGreater(len(item["prompt"]), 800)
                self.assertIn("NOT_LIVE_TESTED", item["runtime_status"])
                self.assertIn("human", item["prompt"].lower())

    def test_near_duplicate_prompts_are_flagged(self):
        # A conservative token-set Jaccard check catches very close copies.
        # It is catalogue hygiene, not a plagiarism or copyright certification.
        token_sets = [
            set(re.findall(r"[a-z0-9]+", item["prompt"].lower()))
            for item in PROMPTS["entries"]
        ]
        for i, left in enumerate(token_sets):
            for j in range(i + 1, len(token_sets)):
                right = token_sets[j]
                union = left | right
                similarity = len(left & right) / len(union) if union else 1.0
                self.assertLess(similarity, 0.90, f"near-duplicate prompts: {PROMPTS['entries'][i]['id']} / {PROMPTS['entries'][j]['id']}")

    def test_every_domain_has_multiple_prompts(self):
        counts = Counter(x["domain"] for x in PROMPTS["entries"])
        self.assertGreaterEqual(len(counts), 20)
        self.assertTrue(all(v >= 4 for v in counts.values()))

    def test_blueprints_are_not_mislabeled_as_shipped_skills(self):
        required = {"id", "domain", "title", "purpose", "inputs", "workflow", "outputs", "guardrails", "validation_requirements", "status"}
        for item in BLUEPRINTS["entries"]:
            with self.subTest(blueprint=item.get("id")):
                self.assertTrue(required.issubset(item))
                self.assertEqual(item["status"], "BLUEPRINT_ONLY")
                self.assertGreaterEqual(len(item["workflow"]), 5)
                self.assertGreaterEqual(len(item["validation_requirements"]), 4)

if __name__ == "__main__":
    unittest.main(verbosity=2)
