import unittest
from test_bayna_print125_20261213 import all_rows, n


def right_rows():
    return [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 142
            and e["source_provenance"].get("print_column") == "right"]


class Print142RightAudit(unittest.TestCase):
    def test_exact_printed_right_column(self):
        expected = "دَعَّمَ دَعْوَةٌ دَعْوَى دِفْءٌ دَفَّأَ دِفَاعٌ دَفْتَرٌ دَفْعٌ دَفَعَ دَفَنَ"
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in right_rows()}, set(map(n, expected.split())))
        for e in right_rows():
            self.assertEqual(e["source_provenance"]["pdf_page"], 146)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_correct_crossrefs_and_form_boundaries(self):
        by_id = {e["id"]: e for e in right_rows()}
        self.assertEqual(by_id["bayna_textbook_v4u09_022"]["source_provenance"]["cross_reference"], n("دَافَعَ"))
        self.assertEqual(by_id["bayna_print142_20261213_008"]["source_provenance"]["cross_reference"], n("دَفَعَ"))
        self.assertIn(n("تَدْعِيمٌ"), by_id["bayna_print142_20261213_001"]["grammar"][0])
        self.assertIn(n("يُدَفِّئُ"), by_id["bayna_print142_20261213_005"]["grammar"][0])
        self.assertNotIn(n("دَعَمَ"), {e["source_provenance"]["printed_headword"] for e in right_rows()})
