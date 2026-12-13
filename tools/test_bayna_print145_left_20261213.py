import unittest
from test_bayna_print125_20261213 import all_rows, n


class Print145LeftAudit(unittest.TestCase):
    def test_exact_printed_left_and_preserved_ids(self):
        rows = [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 145
                and e["source_provenance"].get("print_column") == "left"]
        heads = "دَيْنٌ دِينَارٌ دِيوَانٌ دُيُونٌ"
        self.assertEqual(len(rows), 6)
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in rows}, set(map(n, heads.split())))
        for e in rows:
            self.assertEqual(e["source_provenance"]["pdf_page"], 149)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))
        self.assertTrue({"ind_noun_commerce_20261026_062", "l4u10_009", "l4draft04_012", "l1u9_009"}.issubset({e["id"] for e in rows}))

    def test_debt_religion_and_citation_boundaries(self):
        ids = {e["id"]: e for e in all_rows()}
        debt = ids["ind_noun_commerce_20261026_062"]
        self.assertEqual(debt["source_provenance"]["quran_reference"], "2:282")
        self.assertIn(n("إِذَا تَدَايَنْتُمْ بِدَيْنٍ إِلَى أَجَلٍ مُسَمًّى فَاكْتُبُوهُ."), debt["examples_ar"])
        self.assertEqual(ids["l1u9_009"]["source_provenance"]["quran_reference"], "3:75")
        self.assertEqual(ids["bayna_print145_20261213_014"]["source_provenance"]["cross_reference"], n("دَيْنٌ"))
        self.assertEqual(ids["bayna_textbook_v2u03_023"]["source_provenance"]["print_column"], "right")
