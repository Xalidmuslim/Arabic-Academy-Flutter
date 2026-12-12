import json
from pathlib import Path
import unittest
import unicodedata as U

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

def read(f, i):
    return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)

class Printed77Test(unittest.TestCase):
    def test_right_opening_preserves_quotes_and_textbook_witness(self):
        new = "entries_bayna_print77_20261212.json"
        a = read(new, "bayna_print77_20261212_001")
        b = read("entries_adjectives_cognition_20261025.json", "ind_adjective_cognition_20261025_062")
        c = read(new, "bayna_print77_20261212_003")
        d = read(new, "bayna_print77_20261212_004")
        for r in (a, b, c, d):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (77, 81))
        self.assertEqual(a["examples_ar"][1], N("﴿يَتَجَرَّعُهُ وَلَا يَكَادُ يُسِيغُهُ﴾"))
        self.assertEqual(d["examples_ar"][1], N("﴿فَلَمَّا تَجَلَّى رَبُّهُ لِلْجَبَلِ جَعَلَهُ دَكًّا﴾"))
        self.assertEqual(b["book_references"][0]["printed_glossary_page"], 435)
        self.assertEqual(b["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])
        self.assertIn(N("لِيَصِلَ إِلَى الْمَدِينَةِ"), c["examples_ar"][0])
