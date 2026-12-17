import json
from pathlib import Path
import unicodedata
import unittest

DATA = Path(__file__).resolve().parents[1] / 'assets/data'

def n(s):
    return unicodedata.normalize('NFC', s)

def rows(name):
    return json.loads((DATA / name).read_text())['entries']

def one(name, key):
    return next(row for row in rows(name) if row['id'] == key)

class Print363Right(unittest.TestCase):
    def test_confirmed_new_headwords_and_quote(self):
        items = rows('entries_bayna_print363_right_20261217.json')
        self.assertEqual([x['arabic'] for x in items],
                         list(map(n, ['نَمُوذَجِيٌّ', 'نَمَى', 'نَمِيمَةٌ', 'نِهَائِيٌّ'])))
        self.assertIn(n('يَنْمِي'), items[1]['grammar'][0])
        self.assertEqual(items[2]['example_evidence'][1], 'printed_quran_full_verse')
        self.assertTrue(items[2]['examples_ar'][1].endswith(n('بِنَمِيمٍ')))
        self.assertEqual(len(items[3]['additional_meanings_ar']), 1)
        self.assertTrue(all(x['source_provenance']['pdf_page'] == 366 for x in items))

    def test_existing_ids_and_scoped_examples(self):
        verb = one('entries_level2_13_14.json', 'l2u13_029')
        day = one('entries_bayna_textbook_v2u14_20261210.json', 'bayna_textbook_v2u14_059')
        end = one('entries_level3_15_16.json', 'l3u16_015')
        self.assertTrue(all(x['book_references'] for x in [verb, day, end]))
        self.assertIn(n('يُنَمِّي الْمُوَاطِنُ وَطَنَهُ بِالْعَمَلِ وَالْعِلْمِ.'), verb['examples_ar'])
        self.assertEqual(day['example_evidence'][0], 'printed_quran_excerpt')
        self.assertTrue(day['examples_ar'][0].endswith(n('وَالنَّهَارَ')))
        self.assertEqual(end['example_evidence'].count('printed_source_example'), 4)
