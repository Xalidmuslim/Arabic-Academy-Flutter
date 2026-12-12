import json
from pathlib import Path
import unicodedata as U
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

class PrintedPage72Test(unittest.TestCase):
    def test_opening_records_three_witnesses_and_separates_cross_references(self):
        def read(f, i):
            return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)
        b = read("entries_bayna_print72_20261212.json", "bayna_print72_20261212_001")
        v = read("entries_bayna_textbook_v4u12_20261212.json", "bayna_textbook_v4u12_013")
        l = read("entries_bayna_textbook_v2u05_20261210.json", "bayna_textbook_v2u05_013")
        self.assertEqual(v["example_evidence"][:3], ["printed_source_example"] * 3)
        self.assertIn(N("بَلَاءً حَسَنًا."), v["examples_ar"][0])
        for z, head in [(b, "بُلْبُل"), (l, "بَلَد")]:
            self.assertEqual(z["source_provenance"]["cross_reference"], N(head))
            self.assertEqual(z["source_provenance"]["pdf_page"], 76)
            self.assertTrue(all(x == "editorial_example_i3rab_reviewed" for x in z["example_evidence"]))
