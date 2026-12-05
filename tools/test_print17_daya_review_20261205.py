"""Regression checks for the two learner entries from print page 17."""
import json
import re
import unicodedata
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "assets/data"
N = lambda s: unicodedata.normalize("NFC", s)

class Print17DayaReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s = json.loads((DATA / "entries_bayna_scan_verified_20261112.json").read_text(encoding="utf-8"))["entries"]
        cls.r = json.loads((DATA / "reviewed_articles_v1.json").read_text(encoding="utf-8"))["entries"]
        cls.x = {e["id"]: e for e in cls.s}
        cls.y = {N(e["arabic"]): e for e in cls.r}

    def test_missing_forms_and_relations(self):
        for i, synonym, antonym in [(372,"ضَيَّعَ","حَفِظَ"),(373,"تَضْيِيعٌ","حِفْظٌ")]:
            x = self.x[f"bayna_scan_v1_{i}"]
            self.assertIn(N(synonym), x["synonyms"])
            self.assertIn(N(antonym), x["antonyms"])
            self.assertIn(N("الْجَذْرُ"), " ".join(x["grammar"]))
            self.assertGreaterEqual(len(x["additional_meanings_ar"]), 2)
        x = self.x["bayna_scan_v1_372"]
        for form in ["أَضِعْ","مُضِيعٌ","مُضَاعٌ"]:
            self.assertIn(N(form), " ".join(x["grammar"]))

    def test_mirror_and_provenance(self):
        self.assertEqual(len(self.s), 571)
        self.assertEqual(len(self.x), 571)
        self.assertEqual(len(self.r), 685)
        for i in [372,373]:
            x = self.x[f"bayna_scan_v1_{i}"]
            y = self.y[N(x["arabic"])]
            self.assertEqual(x["source_provenance"]["pdf_page"], 21)
            self.assertEqual(x["source_provenance"]["printed_page"], 17)
            self.assertEqual(y["source_pdf_page"], 21)
            self.assertEqual([x["meaning_ar"], *x["additional_meanings_ar"]], [d["ar"] for d in y["definition"]])
            self.assertEqual(x["grammar"], [d["ar"] for d in y["grammar"]])
            self.assertEqual(x["examples_ar"], [d["ar"] for d in y["examples"]])
            self.assertEqual(x["usage_note_ar"], y["important"][0]["ar"])
            self.assertTrue(all(any(z["ar"].startswith(t) for z in y["synonyms"]) for t in x["synonyms"]))
            self.assertTrue(all(any(z["ar"].startswith(t) for z in y["contrasts"]) for t in x["antonyms"]))
            for t in [x["meaning_ar"], *x["additional_meanings_ar"], *x["grammar"], *x["examples_ar"], *x["synonyms"], *x["antonyms"], x["usage_note_ar"]]:
                self.assertEqual(t, N(t))
                self.assertFalse(re.search(r"[\u0400-\u04ff]", t))
            self.assertEqual(x["editorial_review"]["status"], "individual_arabic_draft_requires_independent_linguistic_review")

    def test_audit_covers_every_example(self):
        report = json.loads((ROOT / "research/dictionary_sources/print17_daya_review_20261205.json").read_text(encoding="utf-8"))
        self.assertFalse(report["certifies_full_articles"])
        for article in report["articles"]:
            x = self.x[article["id"]]
            self.assertEqual([e["example_ar"] for e in article["examples"]], x["examples_ar"])
            self.assertTrue(all(e["i3rab_ar"] for e in article["examples"]))

if __name__ == "__main__":
    unittest.main()
