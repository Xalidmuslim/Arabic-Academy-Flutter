import json
import unittest
import unicodedata
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets/data"


class BayanRecheck(unittest.TestCase):
    def test_imams_contextual_relations_and_scope_are_in_both_layers(self):
        src = json.loads((DATA / "entries_bayna_print01_restored_20261118.json").read_text())["entries"]
        raw = next(x for x in src if x["id"] == "bayna_print01_restored_20261118_001")
        rev = json.loads((DATA / "reviewed_articles_v1.json").read_text())["entries"]
        overlay = next(x for x in rev if x["arabic"] == raw["arabic"])
        self.assertEqual(raw["arabic"], "أَئِمَّةٌ")
        self.assertEqual(raw["source_provenance"]["pdf_page"], 5)
        self.assertTrue(raw["synonyms"][0].startswith("قُدْوَاتٌ"))
        self.assertTrue(raw["antonyms"][0].startswith("مَأْمُومُونَ"))
        self.assertIn("لَا ضِدٌّ مُطْلَقٌ", raw["antonyms"][0])
        self.assertEqual(len(raw["additional_meanings_ar"]), 1)
        for left, right in [("synonyms", "synonyms"), ("antonyms", "contrasts"),
                            ("grammar", "grammar"), ("examples_ar", "examples")]:
            self.assertEqual(raw[left], [v["ar"] for v in overlay[right]])
            self.assertTrue(all(unicodedata.is_normalized("NFC", s) for s in raw[left]))


if __name__ == "__main__":
    unittest.main()
