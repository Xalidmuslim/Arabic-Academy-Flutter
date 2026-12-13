import unittest
from test_bayna_print125_20261213 import all_rows, n


class Print145RightBottomAudit(unittest.TestCase):
    def test_exact_printed_right_bottom_and_stable_ids(self):
        rows = [e for e in all_rows() if e.get("source_provenance", {}).get("print_segment") == "right_bottom"
                and e["source_provenance"]["printed_page"] == 145]
        heads = "دِيبَاجٌ دِيَةٌ دِيزِلٌ دِيكٌ دِينٌ"
        self.assertEqual(len(rows), 5)
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in rows}, set(map(n, heads.split())))
        for e in rows:
            self.assertEqual(e["source_provenance"]["pdf_page"], 149)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))
        self.assertTrue({"bayna_textbook_v3u11_020", "bayna_textbook_v2u03_023",
                         "ind_noun_transport_20261026_077"}.issubset({e["id"] for e in rows}))

    def test_quran_scope_and_debt_never_merged(self):
        ids = {e["id"]: e for e in all_rows()}
        compensation = ids["bayna_textbook_v3u11_020"]
        self.assertEqual(compensation["source_provenance"]["quran_reference"], "4:92")
        excerpt = n("وَمَنْ قَتَلَ مُؤْمِنًا خَطَأً فَتَحْرِيرُ رَقَبَةٍ مُؤْمِنَةٍ وَدِيَةٌ مُسَلَّمَةٌ إِلَى أَهْلِهِ.")
        self.assertIn(excerpt, compensation["examples_ar"])
        religion = ids["bayna_textbook_v2u03_023"]
        debt = ids["ind_noun_commerce_20261026_062"]
        self.assertEqual(religion["source_provenance"]["quran_reference"], "37:20")
        self.assertEqual(religion["arabic"], n("دِينٌ"))
        self.assertEqual(debt["arabic"], n("دَيْنٌ"))
        self.assertNotEqual(debt.get("source_provenance", {}).get("print_column"), "right")
