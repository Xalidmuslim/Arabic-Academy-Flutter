import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets/data'

class LessonEightLabels(unittest.TestCase):
    def test_existing_words_are_linked_to_exercise_not_index(self):
        for file, key, order in (
            ('entries_level4_draft_15_16.json', 'l4u16_022', 103),
            ('entries_bayna_textbook_v1u6_20261209.json', 'bayna_textbook_v1u6_033', 104),
        ):
            with self.subTest(key=key):
                entries = json.loads((DATA / file).read_text())['entries']
                card = next(x for x in entries if x['id'] == key)
                refs = [r for r in card['book_references']
                        if r['book'] == r['chapter'] == 1
                        and r.get('source_type') == 'print_textbook_lesson_word']
                self.assertEqual(len(refs), 1)
                ref = refs[0]
                self.assertEqual((ref['index'], ref['printed_lesson_page'],
                                  ref['pdf_lesson_page']), (order, 22, 44))
                self.assertNotIn('printed_glossary_position', ref)
                self.assertEqual(card['book_reference'], card['book_references'][0])
                self.assertEqual(len(card['example_evidence']), len(card['examples_ar']))
                self.assertTrue(any(x.endswith('.pdf#page=44') for x in card['sources']))
