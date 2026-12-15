import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print281_right_20261215.json'
L = 'entries_bayna_print281_left_20261215.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)





class Print281(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'كَتَمَ كِتْمَانٌ كُتَيِّبٌ كَتِيبَةٌ'), (L, 'left', 'كَثَّرَ كَحَّ كَحَّةٌ كَحَلَ كُحْلٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (281, 286, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_prescription_and_distinct_citations(self):
        a = card('entries.json', 'demo30')
        self.assertIn(n('مَبْنِيٌّ لِلْمَجْهُولِ'), a['usage_note_ar'])
        self.assertEqual(a['source_provenance']['quran_reference'], '2:183')
        b = card(R, 'bayna_print281_right_20261215_935')
        self.assertEqual(b['source_provenance']['secondary_quran_reference'], '5:61')
        self.assertEqual(b['example_evidence'][2:4], ['printed_quran_excerpt', 'printed_quran_excerpt'])
