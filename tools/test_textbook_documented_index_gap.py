import unittest

from validate_dictionary import validate_unit_indices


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
