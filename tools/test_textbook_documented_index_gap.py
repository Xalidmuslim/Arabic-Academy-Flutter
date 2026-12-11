import unittest

from validate_dictionary import textbook_position, validate_unit_indices


class DocumentedGlossaryGapTest(unittest.TestCase):
    def test_only_documented_gap_can_precede_verified_positions(self):
        actual = set(range(1, 84)) - {77}
        validate_unit_indices(4, 4, actual, {42, 43, 44, 45, 46, 47})
        for book, chapter, indices, positions in (
            (4, 3, actual, {42}),
            (4, 4, actual - {76}, {42}),
            (4, 4, actual, set()),
            (4, 4, actual, {41, 42}),
        ):
            with self.subTest(book=book, chapter=chapter, indices=len(indices), positions=positions):
                with self.assertRaises(AssertionError):
                    validate_unit_indices(book, chapter, indices, positions)

    def test_contiguous_indices_pass_before_and_after_gap_is_resolved(self):
        validate_unit_indices(4, 4, set(range(1, 77)), set(range(1, 41)))
        validate_unit_indices(4, 4, set(range(1, 84)), set(range(1, 48)))

    def test_unit_ten_unresolved_position_does_not_shift_numbering(self):
        actual = set(range(1, 42)) - {36}
        validate_unit_indices(4, 10, actual, set(range(1, 17)) - {11})
        for b, c, indices, positions in (
            (4, 9, actual, {12}),
            (4, 10, actual - {35}, {12}),
            (4, 10, actual, {11, 12}),
            (4, 10, actual, {1, 10}),
        ):
            with self.subTest(book=b, chapter=c, positions=positions):
                with self.assertRaises(AssertionError):
                    validate_unit_indices(b, c, indices, positions)

    def test_unit_ten_counts_both_vowel_distinct_forms_in_last_row(self):
        ref = {
            "source_type": "print_textbook_index_position",
            "source_url": "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=218",
            "attribution_note": "Test of positional bounds only.",
            "book": 4, "part": 2, "chapter": 10,
            "printed_glossary_page": 434, "pdf_glossary_page": 218,
            "printed_glossary_position": 45, "printed_headword": "وِقَايَةٌ", "index": 70,
        }
        self.assertEqual(textbook_position(ref), 45)
        with self.assertRaises(AssertionError):
            textbook_position(dict(ref, printed_glossary_position=46, index=71))
