import json
from pathlib import Path
import unittest
import unicodedata as U

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

def read(f, i):
    return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)

class Printed78Test(unittest.TestCase):
    def test_right_opening_preserves_the_printed_plural_and_distinguishes_causation(self):
        new = "entries_bayna_print78_20261212.json"
        a = read("entries_editorial_health_anatomy_20261027.json", "editorial_health_anatomy_20261027_181")
        b, c, d, e = (read(new, f"bayna_print78_20261212_{i:03d}") for i in range(2, 6))
        for r in (a, b, c, d, e):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (78, 82))
        self.assertEqual(a["source_provenance"]["cross_reference"], N("حَصَّنَ"))
        self.assertIn(N("لَازِمٌ"), b["grammar"][0])
        self.assertEqual(c["source_provenance"]["cross_reference"], N("حَطَّمَ"))
        self.assertEqual(d["arabic"], N("تُحَفٌ"))
        self.assertEqual(d["source_provenance"]["cross_reference"], e["arabic"])
        self.assertNotEqual(d["id"], e["id"])
        self.assertIn(N("مِنَ التُّحَفِ"), e["examples_ar"][0])
