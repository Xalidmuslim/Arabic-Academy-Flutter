import unittest
from test_bayna_print125_20261213 import all_rows, n


def left_rows():
    return [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 142
            and e["source_provenance"].get("print_column") == "left"]


class Print142LeftAudit(unittest.TestCase):
    def test_exact_printed_left_column(self):
        expected = "دَفِينٌ دَقَّ دِقَّةٌ دَقَّقَ دَقِيقٌ دَقِيقَةٌ دَكَّ"
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in left_rows()}, set(map(n, expected.split())))
        for e in left_rows():
            self.assertEqual(e["source_provenance"]["pdf_page"], 146)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_verb_vowels_and_continuation(self):
        by_id = {e["id"]: e for e in left_rows()}
        row = by_id["bayna_print142_20261213_012"]
        self.assertIn(n("يَدُقُّ"), row["grammar"][0])
        self.assertIn(n("يَدِقُّ"), row["grammar"][0])
        self.assertEqual(by_id["l4draft01_021"]["source_provenance"]["cross_reference"], n("دَقَّ"))
        self.assertEqual(by_id["bayna_print142_20261213_017"]["source_provenance"]["continuation_printed_page"], 143)
