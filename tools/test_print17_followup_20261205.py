import json
import re
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: unicodedata.normalize("NFC", s)

class Print17Followup(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s = json.loads((DATA / "entries_bayna_scan_verified_20261112.json").read_text(encoding="utf-8"))["entries"]
        cls.r = json.loads((DATA / "reviewed_articles_v1.json").read_text(encoding="utf-8"))["entries"]
        cls.x = {e["id"]: e for e in cls.s}
        cls.y = {N(e["arabic"]): e for e in cls.r}

    def test_targeted_editorial_regressions(self):
        for i, field, expected in [
            (371, "meaning_ar", "صُدُورُ الضَّوْءِ"),
            (374, "additional_meanings_ar", "تَرْكِيبِ الْإِضَافَةِ"),
            (375, "additional_meanings_ar", "التَّخْصِيصَ"),
            (383, "usage_note_ar", "جَعْلُ الْجِسْمِ"),
            (385, "usage_note_ar", "ضَغَائِنُ"),
            (386, "additional_meanings_ar", "الْأَشْكَالِ الْهَنْدَسِيَّةِ"),
            (396, "grammar", "طُرْشٌ"),
        ]:
            with self.subTest(id=i):
                v = self.x[f"bayna_scan_v1_{i}"][field]
                self.assertIn(N(expected), N(" ".join(v) if isinstance(v, list) else v))

    def test_mirror_provenance_and_unicode(self):
        self.assertEqual(len(self.s), 571)
        self.assertEqual(len(self.x), 571)
        self.assertEqual(len(self.r), 685)
        for i in [371,374,375,383,385,386,396]:
            x = self.x[f"bayna_scan_v1_{i}"]
            y = self.y[N(x["arabic"])]
            self.assertEqual(x["source_provenance"]["pdf_page"], 21)
            self.assertEqual(x["source_provenance"]["printed_page"], 17)
            self.assertEqual(y["source_pdf_page"], 21)
            self.assertEqual([x["meaning_ar"], *x["additional_meanings_ar"]], [d["ar"] for d in y["definition"]])
            self.assertEqual(x["grammar"], [d["ar"] for d in y["grammar"]])
            self.assertEqual(x["examples_ar"], [d["ar"] for d in y["examples"]])
            self.assertEqual(x["usage_note_ar"], y["important"][0]["ar"])
            self.assertEqual(x["editorial_review"]["status"], "individual_arabic_draft_requires_independent_linguistic_review")
            for t in [x["meaning_ar"], *x["additional_meanings_ar"], *x["grammar"], *x["examples_ar"], x["usage_note_ar"]]:
                self.assertEqual(t, N(t))
                self.assertFalse(re.search(r"[\u0400-\u04ff]", t))

if __name__ == "__main__":
    unittest.main()
