import json
from pathlib import Path
import unittest
from unicodedata import normalize

DATA=Path(__file__).resolve().parents[1]/'assets/data'


def card(file,key):
    return next(x for x in json.loads((DATA/file).read_text())['entries'] if x['id']==key)


def n(s):
    return normalize('NFC',s)


class Print364LeftTail(unittest.TestCase):
    def test_three_restorations_and_distinct_nile_masdar(self):
        rows=json.loads((DATA/'entries_bayna_print364_left_tail_20261217.json').read_text())['entries']
        self.assertEqual([x['arabic'] for x in rows],list(map(n,['نِيرَانٌ','نَيْلٌ','النِّيلُ'])))
        self.assertEqual(rows[1]['source_provenance']['cross_reference'],n('نَالَ'))
        self.assertIn(n('الْخُرْطُومِ'),rows[2]['meaning_ar'])
        self.assertTrue(all(not x['book_references'] for x in rows))

    def test_meteorites_keep_ids_and_separate_atmospheric_gloss(self):
        for f,key in [('entries_advanced_astronomy_20261025.json','editorial_astronomy_20261025_016'),
                      ('entries_editorial_astronomy_20261026.json','editorial_astronomy_20261026_169')]:
            x=card(f,key)
            self.assertEqual(x['arabic'],n('نَيْزَكٌ'))
            self.assertEqual(x['source_provenance']['printed_page'],364)
            self.assertIn(n('شِهَابٌ'),x['usage_note_ar'])
            self.assertFalse(any('نَيِزَكٍ' in e for e in x['examples_ar']))
            self.assertIn('https://science.nasa.gov/solar-system/meteors-meteorites/',x['sources'])
