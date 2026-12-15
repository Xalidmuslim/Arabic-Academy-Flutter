import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print279_right_20261215.json'
L = 'entries_bayna_print279_left_20261215.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)





class Print279(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'كَافَّةٌ كَافَحَ كَالَ كَالِحٌ'), (L, 'left', 'كَاهِنٌ كَبَا كِبَارٌ كَبَتَ كَبَحَ كَبَّدَ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (279, 284, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_copula_two_citations_and_liver_ids(self):
        a = card('entries.json', 'l1u7_026')
        self.assertIn(n('تَمَامِهِ'), ' '.join(a['grammar']))
        self.assertEqual(a['source_provenance']['secondary_quran_reference'], '2:280')
        self.assertEqual(a['example_evidence'][1:3], ['printed_quran_excerpt', 'printed_quran_excerpt'])
        for f, i in [('entries_editorial_health_anatomy_20261027.json', 'editorial_health_anatomy_20261027_058'), ('entries_nouns_health_20261025.json', 'ind_noun_health_20261025_076')]:
            e = card(f, i)
            self.assertEqual(n(e['arabic']), n('كَبِدٌ'))
            self.assertIn('https://www.ncbi.nlm.nih.gov/books/NBK500014/', e['sources'])
