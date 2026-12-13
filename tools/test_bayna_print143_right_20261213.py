import unittest
from test_bayna_print125_20261213 import all_rows, n


class Print143RightAudit(unittest.TestCase):
    def test_exact_printed_right_column(self):
        rows = [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 143
                and e["source_provenance"].get("print_column") == "right"]
        heads = "دُكَّانٌ دُكْتُورٌ دُكْتُورَاهْ دَلَّ دَلَائِلُ دَلَّلَ دَلْوٌ دَلِيلٌ"
        self.assertEqual(len(rows), 11)
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in rows}, set(map(n, heads.split())))
        for e in rows:
            self.assertEqual(e["source_provenance"]["pdf_page"], 147)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_verse_boundary_and_cross_references(self):
        ids = {e["id"]: e for e in all_rows()}
        prior = ids["bayna_print142_20261213_017"]
        self.assertIn(n("إِذَا دُكَّتِ الْأَرْضُ دَكًّا دَكًّا"), prior["examples_ar"])
        self.assertNotIn(n("كَلَّا"), "".join(prior["examples_ar"]))
        plurals = ids["bayna_print143_20261213_005"]
        self.assertEqual(plurals["source_provenance"]["cross_reference"], n("دَلِيلٌ"))
        self.assertIn(n("أَدِلَّةٌ"), plurals["usage_note_ar"])
        guide = ids["l2u14_019"]
        self.assertEqual(guide["source_provenance"]["continuation_print_column"], "left")
        self.assertIn(n("دَلِيلِ الْهَاتِفِ"), "".join(guide["examples_ar"]))
