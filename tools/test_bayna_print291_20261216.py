import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print291_right_20261216.json'
L = 'entries_bayna_print291_left_20261216.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize("NFC", text)

class Print291(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'لَبِيبٌ لَبَّيْكَ لِتْرٌ لِثَامٌ لِثَةٌ لُثْغَةٌ لَثَمَ لِجَانٌ لُجُوءٌ'),
                                 (L, 'left', 'لِحَافٌ لَحْدٌ لَحِسَ لَحَنَ لِحْيَةٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (291, 296, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_alternate_scan_for_continuation(self):
        row = card(L, 'bayna_print291_left_20261216_1053')
        proof = row['source_provenance']
        self.assertEqual((proof['print_continuation_page'], proof['print_continuation_pdf_page']), (292, 296))
        self.assertEqual(proof['print_continuation_source_sha256'], 'af6729510f9a1c6076952542909a38859f87a8577cb6171b0b9c17e54c6d94f6')
        self.assertEqual(row['example_evidence'], ['printed_hadith_excerpt', 'printed_quran_excerpt'])
        self.assertEqual(card(R, 'bayna_print291_right_20261216_1047')['source_provenance']['cross_reference'], n('لَجْنَةٌ'))
