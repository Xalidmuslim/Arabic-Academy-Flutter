import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print280_right_20261215.json'
L = 'entries_bayna_print280_left_20261215.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)





class Print280(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'كَبَدٌ كَبَّرَ كَبُرَ كُبْرَى كِبْرِيَاءُ كَبَّلَ كَبْوَةٌ'), (L, 'left', 'كُتَّابٌ كِتَابَةٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (280, 285, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_distinct_homographs_and_continuation(self):
        a = card(L, 'bayna_print280_left_20261215_933')
        self.assertIn(n('كَتَاتِيبُ'), ' '.join(a['grammar']))
        self.assertIn(n('جَمْعُ تَكْسِيرٍ'), ' '.join(a['grammar']))
        b = card(R, 'bayna_print280_right_20261215_932')
        self.assertEqual(b['source_provenance']['print_continuation_column'], 'left')
        c = card('entries.json', 'demo2')
        self.assertEqual(c['source_provenance']['secondary_quran_reference'], '2:176')
        self.assertEqual(c['example_evidence'][1:4:2], ['printed_quran_full_verse', 'printed_quran_full_verse'])
