import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
PRINT = 'entries_bayna_print232_left_20261215.json'


def n(s):
    return unicodedata.normalize('NFC', s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, id):
    return next(e for e in read(name)['entries'] if e['id'] == id)


class Print232Left(unittest.TestCase):
    def assert_left(self, entry, page):
        for key in ('source_provenance', 'visual_verification'):
            proof = entry[key]
            self.assertEqual((proof['printed_page'], proof['print_column'], proof['print_segment']), (page, 'left', 'left'))

    def test_heads_provenance(self):
        batch = read(PRINT)
        self.assertIn(PRINT, json.dumps(read('corpus_manifest.json'), ensure_ascii=False))
        self.assertEqual([x['arabic'] for x in batch['entries']], list(map(n, ['عَسْكَرٌ','عَشَائِرُ'])))
        for rec in batch['entries']:
            self.assert_left(rec, 232)
        for rec in read('entries_bayna_print231_left_20261215.json')['entries']:
            self.assert_left(rec, 231)

    def test_vowels_and_quote_boundaries(self):
        dinner, night = [card('entries.json', id) for id in ('l1u5_005','l1u6_025')]
        self.assertEqual((dinner['arabic'],night['arabic']),(n('عَشَاءٌ'),n('عِشَاءٌ')))
        self.assertEqual(night['examples_ar'][:3], list(map(n, ['وَجَاءُوا أَبَاهُمْ عِشَاءً يَبْكُونَ','صَلَّيْتُ الْعِشَاءَ، ثُمَّ تَنَاوَلْتُ الْعَشَاءَ.','وَمِنْ بَعْدِ صَلَاةِ الْعِشَاءِ'])))
        self.assertEqual(night['example_evidence'][:3], ['printed_quran_full_verse','printed_source_example','printed_quran_excerpt'])
        count = card('entries_bayna_textbook_v1u15_20261209.json','bayna_textbook_v1u15_040')
        self.assertEqual(count['source_provenance']['continued_printed_page'], 233)
        self.assertEqual(count['examples_ar'][0], n('اِشْتَرَيْتُ الثَّوْبَ بِعِشْرِينَ رِيَالًا.'))
        self.assertEqual(count['book_reference']['printed_glossary_position'], 40)
        ten = card('entries_bayna_textbook_v1u2_20261208.json','bayna_textbook_v1u2_025')
        bond = card('entries_bayna_textbook_v4u12_20261212.json','bayna_textbook_v4u12_043')
        self.assertEqual((ten['arabic'],bond['arabic']),(n('عَشَرَةٌ'),n('عِشْرَةٌ')))
