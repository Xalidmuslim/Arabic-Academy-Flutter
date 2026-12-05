"""Verify displayed example analyses remain tied to their audited sentences."""
import json
import re
import unittest
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "assets/data"
AUDITS = ROOT / "research/dictionary_sources"
N = lambda s: unicodedata.normalize("NFC", s)

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

class ExampleEvidenceIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = {e["id"]: e for e in load(
            DATA / "entries_bayna_scan_verified_20261112.json")["entries"]}
        cls.reviewed = {N(e["arabic"]): e for e in load(
            DATA / "reviewed_articles_v1.json")["entries"]}

    def check_example(self, entry_id, sentence, lines, complete):
        source = self.source[entry_id]
        self.assertIn(sentence, source["examples_ar"])
        matches = [e for e in self.reviewed[N(source["arabic"])]["examples"]
                   if e["ar"] == sentence]
        self.assertEqual(len(matches), 1)
        fact = matches[0]
        if complete:
            self.assertTrue(fact["i3rab_complete"])
        if complete or not fact["i3rab_complete"]:
            expected = lines if isinstance(lines, list) else [lines]
            self.assertEqual(fact["i3rab_ar"], [t.strip() for t in expected])

    def test_existing_partial_audits_are_not_lost(self):
        for name in (
            "selected_i3rab_print16_19_20261121.json",
            "i3rab_batch48_print16_19_20261121.json",
            "i3rab_batch45_remaining_print16_19_20261121.json",
        ):
            for e in load(AUDITS / name)["examples"]:
                with self.subTest(id=e["source_entry_id"]):
                    self.check_example(e["source_entry_id"], e["example_ar"],
                                       e["i3rab_ar"], False)

    def test_complete_audits_are_attached_to_the_exact_sentence(self):
        for article in load(AUDITS / "print17_daya_review_20261205.json")["articles"]:
            for e in article["examples"]:
                self.check_example(article["id"], e["example_ar"], e["i3rab_ar"], True)

    def test_optional_analysis_and_labels_are_well_formed(self):
        for article in self.reviewed.values():
            self.assertTrue(set(article.get("source_labels", {})).issubset(article["source_urls"]))
            for example in article["examples"]:
                if "i3rab_ar" not in example:
                    self.assertNotIn("i3rab_complete", example)
                    continue
                self.assertIsInstance(example["i3rab_complete"], bool)
                self.assertIsInstance(example["i3rab_ar"], list)
                self.assertTrue(example["i3rab_ar"])
                for line in example["i3rab_ar"]:
                    self.assertTrue(re.search(r"[\u0621-\u064a]", line))
                    self.assertFalse(re.search(r"[\u0400-\u04ff]", line))

if __name__ == "__main__":
    unittest.main()
