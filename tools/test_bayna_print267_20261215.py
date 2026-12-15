import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print267_right_20261215.json'
L = 'entries_bayna_print267_left_20261215.json'


def read(path):
    return json.loads((DATA / path).read_text())


def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)


def n(text):
    return unicodedata.normalize('NFC', text)


class Print267(unittest.TestCase):
    def test_inventory_and_print_masdar_difference(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'قَبِيحٌ قِتَالٌ قَتِيلٌ قَحْطٌ'), (L, 'left', 'قَدَّ قُدَامَى قَدَحٌ قَدَرٌ قَدَّسَ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (267, 272, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
        a = card('entries_bayna_textbook_v2u02_20261209.json', 'bayna_textbook_v2u02_042')
        self.assertIn(n('قَتْلًا وَقِتَالًا'), a['source_provenance']['print_masdar_note'])
        b = card('entries_bayna_textbook_v2u03_20261210.json', 'bayna_textbook_v2u03_054')
        self.assertEqual(b['source_provenance']['quran_references'], ['5:15', '5:19'])

    def test_qadar_qadr_qidr_not_collapsed(self):
        a = card(L, 'bayna_print267_left_20261215_812')
        self.assertEqual(a['arabic'], n('قَدَرٌ'))
        self.assertEqual(a['example_evidence'], ['printed_quran_full_verse'])
        b = card('entries_bayna_textbook_v3u16_20261208.json', 'bayna_textbook_v3u16_044')
        c = card('entries_practical_home_20261025.json', 'editorial_home_20261025_019')
        self.assertEqual([b['arabic'], c['arabic']], list(map(n, ['قَدْرٌ', 'قِدْرٌ'])))
