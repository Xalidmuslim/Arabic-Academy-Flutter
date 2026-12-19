import json
from pathlib import Path
import unicodedata
import unittest

T = 'https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page='
SPECS = {
    'l1u2_026': ('entries.json', 62, 72),
    'bayna_textbook_v1u16_041': ('entries_bayna_textbook_v1u16_20261209.json', 63, 73),
    'bayna_print37_20261206_008': ('entries_bayna_print37_20261206.json', 66, 74),
    'bayna_textbook_v1u4_010': ('entries_bayna_textbook_v1u4_20261209.json', 66, 75),
    'bayna_textbook_v1u4_009': ('entries_bayna_textbook_v1u4_20261209.json', 66, 76),
    'bayna_textbook_v1u4_013': ('entries_bayna_textbook_v1u4_20261209.json', 66, 77),
    'bayna_textbook_v1u6_014': ('entries_bayna_textbook_v1u6_20261209.json', 72, 78),
    'bayna_textbook_v1u6_013': ('entries_bayna_textbook_v1u6_20261209.json', 72, 79),
    'bayna_textbook_v1u1_037': ('entries_bayna_textbook_v1u1_20261208.json', 74, 80),
}


class BayanTopic3LessonWords(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        files = {f for f, _, _ in SPECS.values()} | {'entries_bayna_textbook_v1u3_20261209.json'}
        cls.rows = {e['id']: e for f in files
                    for e in json.loads((Path('assets/data') / f).read_text())['entries']
                    if isinstance(e.get('id'), str)}

    def test_existing_ids_have_real_lesson_witness_not_fake_index(self):
        for key, (_, page, ordering) in SPECS.items():
            with self.subTest(key=key):
                e = self.rows[key]
                refs = [r for r in e['book_references'] if (r['book'], r['chapter']) == (1, 3)]
                self.assertEqual(len(refs), 1)
                r = refs[0]
                self.assertEqual(r['source_type'], 'print_textbook_lesson_word')
                self.assertEqual((r['part'], r['index'], r['printed_lesson_page'],
                                  r['pdf_lesson_page'], r['source_url']),
                                 (1, ordering, page, page + 22, T + str(page + 22)))
                self.assertFalse(any('glossary' in k for k in r))
                self.assertTrue(any(x.get('chapter') != 3 for x in e['book_references']))
                self.assertNotIn(' ', e['arabic'])
                self.assertEqual(e['arabic'], unicodedata.normalize('NFC', e['arabic']))
                self.assertEqual(len(e['examples_ar']), len(e['example_evidence']))

    def test_month_title_and_examples_are_not_misattributed(self):
        month = self.rows['bayna_textbook_v1u16_041']
        self.assertIn('مُحْرِمٌ', month['usage_note_ar'])
        self.assertIn('مُحَرَّم', month['book_references'][-1]['printed_headword'])
        self.assertNotIn('source_provenance', month)
        bathroom = self.rows['l1u2_026']
        self.assertIn('السَّخَّانُ فِي الْحَمَّامِ.', bathroom['examples_ar'])
        self.assertEqual(bathroom['example_evidence'][-1], 'textbook_source_example')
        self.assertIn(T + '272', bathroom['sources'])
        fifth = self.rows['bayna_textbook_v1u3_020']
        self.assertEqual(len([r for r in fifth['book_references'] if r['chapter'] == 3]), 1)
