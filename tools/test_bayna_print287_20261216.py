import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print287_right_20261216.json'
L = 'entries_bayna_print287_left_20261216.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)






class Print287(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'كَمَحَ كَمِدَ كَمَدٌ كَمُلَ كَمَّلَ كَمَّمَ كَمَنَ كَنَّاسٌ كَنَزَ كَنْزٌ'), (L, 'left', 'كُنْهٌ كُنْيَةٌ كَهْرَبَاءُ كَهْفٌ كَهْلٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (287, 292, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_citation_boundaries(self):
        a = card(R, 'bayna_print287_right_20261216_1007')
        p = a['source_provenance']
        self.assertEqual((p['quran_reference'], p['secondary_quran_reference']), ('9:34', '9:35'))
        self.assertEqual(a['example_evidence'][1:3], ['printed_quran_excerpt', 'printed_quran_excerpt'])
        b = card(L, 'bayna_print287_left_20261216_1012')
        self.assertEqual(b['example_evidence'][1], 'printed_quran_full_verse')
