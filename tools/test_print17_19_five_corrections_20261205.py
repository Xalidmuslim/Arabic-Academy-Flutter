import json
import re
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: unicodedata.normalize("NFC", s)

class Print17To19FiveCorrections(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s = json.loads((DATA / "entries_bayna_scan_verified_20261112.json").read_text(encoding="utf-8"))["entries"]
        cls.r = json.loads((DATA / "reviewed_articles_v1.json").read_text(encoding="utf-8"))["entries"]
        cls.x = {e["id"]: e for e in cls.s}
        cls.y = {N(e["arabic"]): e for e in cls.r}

    def test_corrected_semantics(self):
        for i, field, expected in [
            (370, "meaning_ar", "أَشْرَقَ"),
            (400, "meaning_ar", "أَخْمَدَ"),
            (403, "usage_note_ar", "يَخْتَلِفُ"),
            (420, "usage_note_ar", "مَصْدَرُ الْفِعْلِ"),
            (428, "usage_note_ar", "وَلَوْ كَانَ عَرَبِيًّا"),
        ]:
            with self.subTest(id=i):
                self.assertIn(N(expected), N(self.x[f"bayna_scan_v1_{i}"][field]))

    def test_mirrors_and_provenance(self):
        self.assertEqual(len(self.s), 571)
        self.assertEqual(len(self.r), 685)
        self.assertEqual(len(self.x), len(self.s))
        for i, page in [(370,21),(400,22),(403,22),(420,23),(428,23)]:
            x = self.x[f"bayna_scan_v1_{i}"]
            y = self.y[N(x["arabic"])]
            self.assertEqual(x["source_provenance"]["pdf_page"], page)
            self.assertEqual(x["source_provenance"]["printed_page"], page-4)
            self.assertEqual(y["source_pdf_page"], page)
            self.assertEqual([x["meaning_ar"], *x["additional_meanings_ar"]], [d["ar"] for d in y["definition"]])
            self.assertEqual(x["grammar"], [d["ar"] for d in y["grammar"]])
            self.assertEqual(x["examples_ar"], [d["ar"] for d in y["examples"]])
            self.assertEqual(x["usage_note_ar"], y["important"][0]["ar"])
            self.assertEqual(x["editorial_review"]["status"], "individual_arabic_draft_requires_independent_linguistic_review")
            for t in [x["meaning_ar"], *x["additional_meanings_ar"], *x["grammar"], *x["examples_ar"], x["usage_note_ar"]]:
                self.assertEqual(t, N(t))
                self.assertFalse(re.search(r"[\u0400-\u04ff]", t))

    def test_additional_examples(self):
        for i, example in [(370,"أَضَاءَ الْمِصْبَاحُ بَعْدَ عَوْدَةِ التَّيَّارِ الْكَهْرَبَائِيِّ."),(400,"أَطْفَأَ رَجُلُ الْإِطْفَاءِ النَّارَ.")]:
            self.assertIn(N(example), self.x[f"bayna_scan_v1_{i}"]["examples_ar"])

if __name__ == "__main__":
    unittest.main()
