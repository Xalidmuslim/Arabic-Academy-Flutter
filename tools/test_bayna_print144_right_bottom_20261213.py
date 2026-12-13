import unittest
from test_bayna_print125_20261213 import all_rows, n


class Print144RightBottomAudit(unittest.TestCase):
    def test_exact_printed_right_and_retained_ids(self):
        rows = [e for e in all_rows() if e.get("source_provenance", {}).get("print_segment") == "right_bottom"
                and e["source_provenance"]["printed_page"] == 144]
        heads = "دَهْرٌ دُهِشَ دَهْشَةٌ دُهْنٌ دَهِيَ دَوَاءٌ"
        self.assertEqual(len(rows), 6)
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in rows}, set(map(n, heads.split())))
        for e in rows:
            self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (144, 148))
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))
        self.assertTrue({"l3u08_018", "l1u15_008"}.issubset({e["id"] for e in rows}))

    def test_passive_form_and_printed_quotation_boundary(self):
        ids = {e["id"]: e for e in all_rows()}
        stunned = ids["bayna_print144_20261213_007"]
        self.assertIn(n("يُدْهَشُ"), stunned["grammar"][0])
        self.assertIn(n("يَدْهَشُ"), stunned["grammar"][0])
        medicine = ids["l1u15_008"]
        quotation = n("مَا أَنْزَلَ اللَّهُ مِنْ دَاءٍ إِلَّا أَنْزَلَ لَهُ دَوَاءً…")
        self.assertIn(quotation, medicine["examples_ar"])
        self.assertEqual(medicine["example_evidence"][medicine["examples_ar"].index(quotation)], "printed_source_example")
        self.assertIn(n("الطَّبَرَانِيُّ"), medicine["source_provenance"]["hadith_reference"])
        self.assertEqual(ids["bayna_print144_20261213_009"]["source_provenance"]["quran_reference"], "23:20")
