import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print272_right_20261215.json'
L = 'entries_bayna_print272_left_20261215.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)

class Print272(unittest.TestCase):
    def test_inventory_and_independent_vocalizations(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'قَصَمَ قُصْوَى قَصِيدَةٌ قُضَاةٌ قَضَايَا قُضْبَانٌ قَضَمَ'), (L, 'left', 'قَضِيبٌ قَطْ قَطُّ قِطَاعٌ قَطَّبَ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (272, 277, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
        a = card('entries_level3_09_10.json', 'l3u10_010')
        self.assertEqual(a['source_provenance']['printed_headword'], n('قِطٌّ'))
    def test_short_excerpts_and_first_print_sense(self):
        b = card('entries.json', 'l1u10_032')
        self.assertEqual(b['source_provenance']['quran_references'], ['17:23', '28:15'])
        self.assertEqual(b['example_evidence'][6], 'printed_quran_excerpt')
        self.assertTrue(b['examples_ar'][0].endswith(n('وَبِالْوَالِدَيْنِ إِحْسَانًا')))
        c = card(R, 'bayna_print272_right_20261215_853')
        self.assertEqual(c['example_evidence'][0], 'printed_quran_full_verse')
