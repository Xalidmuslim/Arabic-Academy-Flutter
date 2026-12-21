import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1]
LIST = (
    ('l1u4_001', 17, 207),
    ('l1u6_021', None, 258),
    ('l1u6_022', 19, 227),
    ('l1u6_023', 22, 238),
    ('l1u6_024', 34, 331),
    ('l1u6_025', 21, 237),
    ('l1u6_026', 36, 343),
)

class Topic6FirstDialogue(unittest.TestCase):
    def test_book_links_distinguish_dialogue_from_index(self):
        rows = {r['id']: r for r in json.loads(
            (ROOT/'assets/data/entries.json').read_text())['entries']}
        for key, pos, pdf in LIST:
            with self.subTest(id=key):
                row = rows[key]
                ref, = (r for r in row['book_references']
                        if (r['book'], r['chapter']) == (1, 6)
                        and 'verified_lesson_phrase' in r)
                self.assertEqual((ref['printed_lesson_page'],
                                  ref['pdf_lesson_page']), (136, 158))
                if pos is None:
                    self.assertEqual(ref['source_type'], 'print_textbook_lesson_word')
                    self.assertNotIn('printed_glossary_position', ref)
                    self.assertEqual(ref['verified_textbook_witness_type'],
                                     'first_lesson_dialogue_and_diagram')
                    self.assertEqual(ref['verified_lesson_phrase'],
                                     normalize('NFC', 'أُصَلِّي الْفَجْرَ فِي الْبَيْتِ.'))
                else:
                    self.assertEqual(ref['source_type'], 'print_textbook_index_position')
                    self.assertEqual(ref['printed_glossary_position'], pos)
                self.assertEqual(row['source_provenance']['pdf_page'], pdf)
                self.assertEqual(len(row['examples_ar']), len(row['example_evidence']))
                example_index = row['examples_ar'].index(ref['verified_lesson_phrase'])
                self.assertEqual(row['example_evidence'][example_index],
                                 'printed_textbook_lesson_example')
                for t in (row['usage_note_ar'], *row['grammar'], *row['examples_ar']):
                    self.assertEqual(t, normalize('NFC', t))
                    self.assertNotRegex(t, '[А-Яа-яЁё]')
