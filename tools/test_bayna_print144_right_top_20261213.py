import unittest
from test_bayna_print125_20261213 import all_rows, n


class Print144RightTopAudit(unittest.TestCase):
    def test_exact_printed_top_and_existing_id(self):
        rows = [e for e in all_rows() if e.get("source_provenance", {}).get("print_segment") == "right_top"
                and e["source_provenance"]["printed_page"] == 144]
        heads = "دَنِيءٌ دُنْيَا دَهَا دَهَاءٌ دُهَاةٌ"
        self.assertEqual(len(rows), 5)
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in rows}, set(map(n, heads.split())))
        for e in rows:
            self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (144, 148))
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))
        self.assertIn("bayna_textbook_v3u14_043", {e["id"] for e in rows})

    def test_lexical_attachment_disagreements_are_not_finalized(self):
        ids = {e["id"]: e for e in all_rows()}
        hit = ids["bayna_print144_20261213_003"]
        self.assertEqual(hit["source_provenance"]["printed_masdar_as_read"], n("دَهَاءً"))
        self.assertIn(n("دَهْوٌ"), hit["grammar"][0])
        plural = ids["bayna_print144_20261213_005"]
        self.assertEqual(plural["source_provenance"]["cross_reference"], n("دَاهِيَةٌ"))
        self.assertIn(n("دَاهٍ"), plural["grammar"][0])
        for e in (hit, plural):
            self.assertIn("unresolved", e["visual_verification"]["status"])
