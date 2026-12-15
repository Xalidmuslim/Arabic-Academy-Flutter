import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print275_right_20261215.json'
L = 'entries_bayna_print275_left_20261215.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)



class Print275(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'قَلَّمَ قَلَّمَا قُلُوبٌ قَلَى'), (L, 'left', 'قَمَعَ قَمْلَةٌ قِمَمٌ قَنَاةٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (275, 280, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_distinct_senses_and_print_notes(self):
        a = card(R, 'bayna_print275_right_20261215_888')
        self.assertIn(n('قِلًى'), json.dumps(a, ensure_ascii=False))
        self.assertEqual(a['source_provenance']['quran_reference'], '93:3')
        m = card('entries.json', 'l1u12_029')
        self.assertIn('print_definition_review_note', m['source_provenance'])
        self.assertIn('https://science.nasa.gov/moon/facts/', m['sources'])
