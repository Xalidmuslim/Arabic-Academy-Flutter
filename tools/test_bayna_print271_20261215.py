import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print271_right_20261215.json'
L = 'entries_bayna_print271_left_20261215.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)

class Print271(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'قَشَرَ قِشْرٌ قَشْعَرِيرَةٌ قَصَائِدُ قَصَّابٌ قَصَبٌ'), (L, 'left', 'قَصْرٌ قَصُرَ قَصَفَ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (271, 276, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_form_distinctions_and_quotation(self):
        a = card('entries_bayna_textbook_v1u14_20261209.json', 'bayna_textbook_v1u14_045')
        self.assertEqual(a['source_provenance']['cross_reference'], 'قَصَرَ')
        b = card('entries.json', 'l1u14_019')
        self.assertEqual(b['source_provenance']['quran_reference'], '4:101')
        self.assertEqual(b['example_evidence'][1], 'printed_quran_excerpt')
        self.assertTrue(b['examples_ar'][1].endswith(n('مِنَ الصَّلَاةِ')))
        c = card('entries_bayna_textbook_v2u02_20261209.json', 'bayna_textbook_v2u02_044')
        self.assertEqual(c['source_provenance']['printed_headword'], 'قِصَصٌ')
