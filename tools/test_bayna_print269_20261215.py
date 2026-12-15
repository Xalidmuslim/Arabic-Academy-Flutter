import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print269_right_20261215.json'
L = 'entries_bayna_print269_left_20261215.json'


def read(path):
    return json.loads((DATA / path).read_text())


def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)


def n(text):
    return unicodedata.normalize('NFC', text)


class Print269(unittest.TestCase):
    def test_inventory_and_plural_vocalization(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'قَرَّبَ قَرِبَ قُرْبَانٌ قِرْبَةٌ قِرْدٌ قِرَدَةٌ قِرْشٌ'), (L, 'left', 'قَرَصَ قَرَضَ قُرْطٌ قِرْطَاسٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (269, 274, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
        a = card(R, 'bayna_print269_right_20261215_826')
        self.assertIn(n('قِرْدَةٌ'), a['usage_note_ar'])
        self.assertEqual(a['source_provenance']['quran_reference'], '2:65')

    def test_sharing_quotation_and_same_phrase_multiple_verses(self):
        a = card(R, 'bayna_print269_right_20261215_822')
        b = card(R, 'bayna_print269_right_20261215_824')
        self.assertEqual(a['examples_ar'][1], b['examples_ar'][0])
        self.assertEqual(a['source_provenance']['quran_reference'], b['source_provenance']['quran_reference'])
        c = card(R, 'bayna_print269_right_20261215_823')
        self.assertEqual(c['source_provenance']['quran_references'], ['2:35', '7:19'])
