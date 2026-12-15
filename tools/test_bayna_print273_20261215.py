import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print273_right_20261215.json'
L = 'entries_bayna_print273_left_20261215.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)

class Print273(unittest.TestCase):
    def test_inventory_and_homographs(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'قَطَعَ قَطْعٌ قَطَّعَ قُطْعَانٌ قِطْعَةٌ قَطَفَ'), (L, 'left', 'قَطَنَ قَطِيعَةٌ قَعَدَ قَفَصٌ قَفَلَ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (273, 278, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
        a = card(L, 'bayna_print273_left_20261215_875')
        self.assertIn(n('أَقْفَلَ الْبَابَ'), a['source_provenance']['print_conjugation_note'])
    def test_cotton_continuation_and_excerpt_scope(self):
        a = card('entries_practical_textiles_20261025.json', 'editorial_textiles_20261025_001')
        self.assertEqual(a['source_provenance']['print_continuation_column'], 'left')
        b = card(R, 'bayna_print273_right_20261215_867')
        self.assertEqual(b['source_provenance']['quran_reference'], '12:31')
        self.assertEqual(b['example_evidence'][1], 'printed_quran_excerpt')
