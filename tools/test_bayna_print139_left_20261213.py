import unittest

from test_bayna_print125_20261213 import all_rows, n


def left_rows():
    return [
        e for e in all_rows()
        if e.get("source_provenance", {}).get("printed_page") == 139
        and e["source_provenance"]["print_column"] == "left"
    ]


class Print139LeftAudit(unittest.TestCase):
    def test_exact_printed_left_column(self):
        expected = "دَبَّ دَبَّابَةٌ دَبَّرَ دُبُرٌ دِبْلُومٌ دَجَاجٌ دَجَّالٌ دَحَرَ دَحَضَ"
        records = left_rows()
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in records}, set(map(n, expected.split())))
        for e in records:
            self.assertEqual(e["source_provenance"]["pdf_page"], 143)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_continuation_and_not_the_same_verb_as_the_quranic_witness(self):
        by_id = {e["id"]: e for e in left_rows()}
        row = by_id["bayna_textbook_v4u08_028"]
        self.assertEqual(row["source_provenance"]["continuation_printed_page"], 140)
        self.assertEqual(row["source_provenance"]["continuation_pdf_page"], 144)
        self.assertIn(n("لِيُدْحِضُوا مِنْ «أَدْحَضَ»"), row["usage_note_ar"])
        self.assertIn(n("زَلِقَ"), row["additional_meanings_ar"][-1])
        self.assertEqual(row["book_reference"]["printed_glossary_position"], 28)
        self.assertIn(n("دَجَاجَةٌ"), by_id["l1u5_007"]["grammar"][0])
        self.assertIn("printed_source_example", by_id["l1u12_022"]["example_evidence"])
