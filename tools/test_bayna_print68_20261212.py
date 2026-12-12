import json
from pathlib import Path
import unicodedata as U
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

class PrintedPage68Test(unittest.TestCase):
    def test_opening_keeps_distinct_barka_and_barrel_discrepancy(self):
        specs = [
            ("entries_bayna_textbook_v3u02_20261210.json","bayna_textbook_v3u02_012","بَرَكَة","بَرَكَةٌ"),
            ("entries_bayna_print68_20261212.json","bayna_print68_20261212_001","بِرْكَة","بِرْكَةٌ"),
            ("entries_bayna_textbook_v2u16_20261210.json","bayna_textbook_v2u16_015","بِرْمِيل","بَرْمِيلٌ"),
            ("entries_nouns_technology_20261025.json","ind_noun_technology_20261026_054","بَرْنَامَجٌ","بَرْنَامَجٌ"),
            ("entries_bayna_print68_20261212.json","bayna_print68_20261212_002","بُرْهَةٌ","بُرْهَةٌ"),
        ]
        for file, key, printed, ar in specs:
            e = next(e for e in json.loads((D / file).read_text())["entries"] if e["id"] == key)
            self.assertEqual(N(e["arabic"]), N(ar))
            self.assertEqual(e["source_provenance"]["printed_headword"], N(printed))
            self.assertEqual(e["source_provenance"]["pdf_page"], 72)
            self.assertEqual(e["example_evidence"].count("printed_source_example"), 1)
            if key == "bayna_textbook_v2u16_015":
                self.assertIn("وَأَرْبَعِينَ", e["additional_meanings_ar"][0])
            if key == "bayna_textbook_v3u02_012":
                self.assertTrue(e["examples_ar"][0].endswith(N("مِنَ السَّمَاءِ وَالْأَرْضِ.")))
