import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print277_right_20261215.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)





class Print277(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        self.assertIn(f'assets/data/{R}', manifest)
        obj = read(R)
        self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (277, 282, 'right'))
        self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, 'قَوَّمَ قَوَّى'.split())))
    def test_distinct_homographs_and_citations(self):
        a = card('entries_adjectives_material_20261025.json', 'ind_adjective_material_20261025_019')
        v = card('entries_bayna_textbook_v2u07_20261210.json', 'bayna_textbook_v2u07_044')
        self.assertNotEqual(n(a['arabic']), n(v['arabic']))
        self.assertEqual(a['source_provenance']['quran_reference'], '42:19')
        self.assertIn('hadith_variant_note', a['source_provenance'])
        d = card('entries_bayna_textbook_v2u11_20261210.json', 'bayna_textbook_v2u11_050')
        self.assertEqual(d['source_provenance']['quran_reference'], '19:95')
        self.assertEqual(d['example_evidence'][0], 'printed_quran_full_verse')
