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

    def test_subsequent_dialogue_refs_and_original_pages(self):
        for filename, key, position, page, dictionary_page in (
            ('entries.json', 'l1u6_012', 1, 158, 49),
            ('entries_bayna_textbook_v1u6_20261209.json', 'bayna_textbook_v1u6_002', 2, 162, None),
            ('entries_bayna_scan_verified_20261112.json', 'bayna_scan_v1_516', 3, 162, 28),
            ('entries.json', 'l1u6_019', 6, 162, 62),
            ('entries.json', 'demo21', 8, 162, 74),
            ('entries.json', 'level1_topic1_037', 15, 158, 186),
            ('entries.json', 'l1u6_008', 16, 162, 203),
        ):
            with self.subTest(id=key):
                rows = json.loads((ROOT/'assets/data'/filename).read_text())['entries']
                row, = (r for r in rows if r['id'] == key)
                ref, = (r for r in row['book_references']
                        if (r['book'], r['chapter'], r.get('printed_glossary_position')) == (1, 6, position))
                self.assertEqual(ref['pdf_lesson_page'], page)
                self.assertEqual(ref['verified_textbook_witness_type'], 'verified_lesson_dialogue')
                self.assertEqual(row.get('source_provenance', {}).get('pdf_page'), dictionary_page)
                example = ref['verified_lesson_phrase']
                self.assertEqual(example, normalize('NFC', example))
                self.assertEqual(row['example_evidence'][row['examples_ar'].index(example)],
                                 'printed_textbook_lesson_example')
                self.assertEqual(len(row['examples_ar']), len(row['example_evidence']))
                self.assertNotRegex(row['usage_note_ar'], '[А-Яа-яЁё]')
