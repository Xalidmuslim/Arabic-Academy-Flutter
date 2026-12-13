import json
from pathlib import Path
import unittest
from unicodedata import normalize


def get(file, wanted):
    p = Path("assets/data") / file
    return next(row for row in json.loads(p.read_text())["entries"] if row["id"] == wanted)


class BaynaPrint150RightBottomTest(unittest.TestCase):
    def test_existing_ordinal_keeps_two_distinct_quran_witnesses(self):
        row = get("entries_bayna_textbook_v1u4_20261209.json", "bayna_textbook_v1u4_013")
        self.assertEqual(row["book_reference"]["printed_glossary_position"], 13)
        self.assertEqual(row["source_provenance"]["quran_reference"], "18:22")
        self.assertEqual(row["source_provenance"]["additional_quran_reference"], "58:7")
        self.assertEqual(row["example_evidence"][:2], ["printed_source_example"] * 2)

    def test_new_words_keep_case_forms_and_continuation(self):
        f = "entries_bayna_print150_right_bottom_20261213.json"
        hill = get(f, "bayna_print150_20261213_007")
        self.assertIn("رَوَابٍ", hill["grammar"][0])
        self.assertIn("رَوَابِيَ", hill["grammar"][0])
        commerce = get(f, "bayna_print150_20261213_009")
        self.assertEqual(commerce["source_provenance"]["continuation_print_column"], "left")
        self.assertTrue(commerce["examples_ar"][0].endswith(normalize("NFC", "هَذِهِ الْأَيَّامِ.")))

    def test_salary_and_association_keep_existing_ids(self):
        cases = [
            ("entries.json", "l2u06_020", "رَاتِبٌ"),
            ("entries_bayna_textbook_v4u03_20261211.json", "bayna_textbook_v4u03_028", "رَابِطَةٌ"),
        ]
        for file, id_, arabic in cases:
            row = get(file, id_)
            self.assertEqual(row["arabic"], arabic)
            self.assertEqual(row["source_provenance"]["printed_page"], 150)
            self.assertTrue(row["book_reference"])
