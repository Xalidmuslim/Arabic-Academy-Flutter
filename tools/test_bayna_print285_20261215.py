import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print285_right_20261215.json'
L = 'entries_bayna_print285_left_20261215.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)





class Print285(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'كُفْءٌ كِفَاحٌ كُفَّارٌ كَفَّارَةٌ كَفَافٌ كِفَايَةٌ كِفَّةٌ'), (L, 'left', 'كَفَرَ كَفَّرَ كَفَلَ كَفَّنَ كَفَنٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (285, 290, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_cross_column_and_quran_distinctions(self):
        a = card(R, 'bayna_print285_right_20261215_981')
        self.assertEqual(a['source_provenance']['print_continuation_column'], 'left')
        self.assertIn(n('كِفَافٌ'), a['grammar'][0])
        b = card(R, 'bayna_print285_right_20261215_978')
        self.assertEqual(b['source_provenance']['quran_reference'], '5:89')
        self.assertEqual(b['source_provenance']['secondary_quran_reference'], '5:95')
        self.assertEqual(b['example_evidence'], ['printed_quran_excerpt', 'printed_quran_excerpt'])
