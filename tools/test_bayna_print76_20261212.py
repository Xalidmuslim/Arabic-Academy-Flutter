import json
from pathlib import Path
import unittest
import unicodedata as U

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

def read(f,i):
    return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)

class Printed76Test(unittest.TestCase):
    def test_right_opening_preserves_the_masdar_and_quote(self):
        a=read("entries_bayna_print76_20261212.json","bayna_print76_20261212_001")
        b=read("entries_bayna_print76_20261212.json","bayna_print76_20261212_002")
        c=read("entries_daily_food_20261025.json","editorial_daily_food_20261025_020")
        d=read("entries_bayna_textbook_v3u16_20261208.json","bayna_textbook_v3u16_018")
        for r in (a,b,c,d):
            self.assertEqual((r["source_provenance"]["printed_page"],r["source_provenance"]["pdf_page"]),(76,80))
        self.assertEqual(a["source_provenance"]["cross_reference"],N("تَبَرَّمَ"))
        self.assertEqual(b["example_evidence"],["printed_source_example"]*2)
        self.assertEqual(c["source_provenance"]["cross_reference"],N("بَرَّدَ"))
        self.assertEqual(d["examples_ar"][0],N("﴿فَتَبَسَّمَ ضَاحِكًا مِنْ قَوْلِهَا﴾"))
