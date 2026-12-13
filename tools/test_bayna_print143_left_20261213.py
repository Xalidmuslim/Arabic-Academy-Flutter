import unittest
from test_bayna_print125_20261213 import all_rows, n


class Print143LeftAudit(unittest.TestCase):
    def test_exact_printed_left_column(self):
        rows = [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 143
                and e["source_provenance"].get("print_column") == "left"]
        heads = "دَمٌ دِمَاءٌ دَمَارٌ دَمَّرَ دَمَعَ دَمِيمٌ دَنَا دَنَاءَةٌ"
        self.assertEqual(len(rows), 8)
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in rows}, set(map(n, heads.split())))
        for e in rows:
            self.assertEqual(e["source_provenance"]["pdf_page"], 147)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_open_morphology_and_verse_witness(self):
        ids = {e["id"]: e for e in all_rows()}
        prior = ids["bayna_textbook_v3u15_008"]
        self.assertEqual(prior["source_provenance"]["printed_masdar_parent_as_read"], n("دَمَّرَ"))
        self.assertIn("unresolved", prior["visual_verification"]["status"])
        self.assertIn(n("تَدْمِيرًا"), prior["grammar"][0])
        blood = ids["bayna_print143_20261213_009"]
        self.assertEqual(blood["source_provenance"]["quran_reference"], "2:173; 16:115")
        self.assertIn(n("دَمَيَانِ"), blood["grammar"][0])
        adj = ids["bayna_print143_20261213_014"]
        self.assertIn(n("ذَمِيمٌ"), adj["usage_note_ar"])
