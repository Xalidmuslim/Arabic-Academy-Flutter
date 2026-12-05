import json
import re
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))["entries"]

class BayanScanQueue(unittest.TestCase):
    def test_scoped_corrections_and_mirrors(self):
        raw = {x["id"]: x for x in load("entries_bayna_scan_verified_20261112.json")}
        mirror = {x["arabic"]: x for x in load("reviewed_articles_v1.json")}
        for number, word, page, field, needle in (
            (370, "أَضَاءَ", 21, "grammar", "لَازِمٌ وَمُتَعَدٍّ"),
            (400, "أَطْفَأَ", 22, "meaning_ar", "أَخْمَدَ النَّارَ"),
            (403, "إِطْلَاقٌ", 22, "usage_note_ar", "بِغَيْرِ قَيْدٍ"),
            (420, "إِعَانَةٌ", 23, "usage_note_ar", "وَهِيَ مَصْدَرُ الْفِعْلِ"),
            (428, "أَعْجَمِيٌّ", 23, "additional_meanings_ar", "وَلَوْ كَانَ عَرَبِيًّا"),
        ):
            with self.subTest(word=word):
                x = raw[f"bayna_scan_v1_{number}"]
                self.assertEqual(x["arabic"], word)
                self.assertEqual(x["source_provenance"]["pdf_page"], page)
                self.assertEqual(x["source_provenance"]["printed_page"], page - 4)
                val = x[field]
                self.assertIn(unicodedata.normalize("NFC",needle), " ".join(val) if isinstance(val,list) else val)
                y = mirror[word]
                for src,dst in (("grammar","grammar"),("examples_ar","examples")):
                    self.assertEqual(x[src], [z["ar"] for z in y[dst]])
                self.assertEqual([x["meaning_ar"],*x["additional_meanings_ar"]], [z["ar"] for z in y["definition"]])
                self.assertEqual(x["usage_note_ar"], y["important"][0]["ar"])
                parts = [x["meaning_ar"],*x["additional_meanings_ar"],*x["grammar"],*x["examples_ar"],x["usage_note_ar"]]
                self.assertTrue(all(s == unicodedata.normalize("NFC",s) for s in parts))
                self.assertFalse(any(re.search(r"[А-Яа-яЁё]",s) for s in parts))
        self.assertIn("الْمِصْبَاحَ", raw["bayna_scan_v1_400"]["additional_meanings_ar"][0])
        self.assertIn("أَعَاجِمُ", " ".join(raw["bayna_scan_v1_428"]["grammar"]))
        self.assertIn("عَوْدَةِ التَّيَّارِ", raw["bayna_scan_v1_370"]["examples_ar"][-1])

if __name__ == "__main__":
    unittest.main()
