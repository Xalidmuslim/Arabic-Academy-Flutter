import unittest
from test_bayna_print125_20261213 import all_rows, n


class Print145RightTopAudit(unittest.TestCase):
    def test_exact_printed_right_top_and_ids(self):
        rows = [e for e in all_rows() if e.get("source_provenance", {}).get("print_segment") == "right_top"
                and e["source_provenance"]["printed_page"] == 145]
        heads = "دُوَلٌ دَوْلَةٌ دَوْمًا دُونَ دِيَارٌ"
        self.assertEqual(len(rows), 5)
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in rows}, set(map(n, heads.split())))
        for e in rows:
            self.assertEqual(e["source_provenance"]["pdf_page"], 149)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))
        self.assertTrue({"bayna_textbook_v2u04_018", "l2u09_005", "bayna_textbook_v4u01_036"}.issubset({e["id"] for e in rows}))

    def test_scope_and_cross_references(self):
        ids = {e["id"]: e for e in all_rows()}
        self.assertEqual(ids["l1u3_010"]["source_provenance"]["printed_page"], 144)
        self.assertEqual(ids["bayna_textbook_v2u04_018"]["source_provenance"]["cross_reference"], n("دَوْلَةٌ"))
        dawn = ids["bayna_textbook_v4u01_036"]
        self.assertEqual(dawn["source_provenance"]["quran_reference"], "55:62")
        self.assertIn(n("وَمِنْ دُونِهِمَا جَنَّتَانِ."), dawn["examples_ar"])
        self.assertEqual(ids["bayna_print145_20261213_005"]["source_provenance"]["cross_reference"], n("دَارٌ"))
