import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print262_right_20261215.json'
L = 'entries_bayna_print262_left_20261215.json'


def read(path):
    return json.loads((DATA / path).read_text())


def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)


def n(text):
    return unicodedata.normalize('NFC', text)


class Print262(unittest.TestCase):
    def test_inventory_and_tense(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'فَوَّضَ فَوْضَى فَيْءٌ'), (L, 'left', 'فَيْلَقٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (262, 267, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
        x = card(R, 'bayna_print262_right_20261215_773')
        self.assertIn(n('يُفَوِّضُ'), x['grammar'][0])
        self.assertEqual(x['source_provenance']['quran_reference'], '40:44')

    def test_retained_flood_ids_and_hadith_distinction(self):
        for f, ident in [('entries_level3_13_14.json', 'l3u14_031'), ('entries_level2_15_16.json', 'l2u15_023'), ('entries_nouns_environment_20261025.json', 'ind_noun_environment_20261026_020')]:
            x = card(f, ident)
            self.assertEqual(x['arabic'], n('فَيَضَانٌ'))
            self.assertEqual(x['source_provenance']['printed_headword'], n('فَيَضَانٌ'))
        x = card('entries.json', 'l1u7_029')
        self.assertIn(n('امْرَأَةٌ'), x['source_provenance']['hadith_variant_note'])
        self.assertEqual(x['example_evidence'][2], 'printed_source_example')
