import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print278_right_20261215.json'
L = 'entries_bayna_print278_left_20261215.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)





class Print278(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'كَأَنَّ كَابَدَ كَابِرٌ'), (L, 'left', 'كَادِحٌ كَارِثَةٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (278, 283, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_two_roots_and_different_citation_scopes(self):
        a = card('entries_bayna_textbook_v3u01_20261210.json', 'bayna_textbook_v3u01_027')
        self.assertIn(n('يَكَادُ'), ' '.join(a['grammar']))
        self.assertIn(n('يَكِيدُ'), ' '.join(a['grammar']))
        self.assertEqual(a['source_provenance']['quran_reference'], '2:20')
        self.assertEqual(a['source_provenance']['secondary_quran_reference'], '86:15–16')
        self.assertEqual((a['example_evidence'][1], a['example_evidence'][3]), ('printed_quran_two_full_verses', 'printed_quran_excerpt'))
