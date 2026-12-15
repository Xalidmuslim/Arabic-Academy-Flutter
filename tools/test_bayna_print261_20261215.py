import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print261_right_20261215.json'
L = 'entries_bayna_print261_left_20261215.json'


def read(path):
    return json.loads((DATA / path).read_text())


def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)


def n(text):
    return unicodedata.normalize('NFC', text)


class Print261(unittest.TestCase):
    def test_inventory_and_cross_reference(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'فَنِّيٌّ فَنِيَ فَهَّمَ فَوَائِدُ فَوَاتٌ فَوَاتِيرُ فَوَاجِعُ فَوَاحِشُ فَوَارِسُ'), (L, 'left', 'فَوْجٌ فَوْرٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (261, 266, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
        x = card(R, 'bayna_print261_right_20261215_767')
        self.assertEqual(x['source_provenance']['cross_reference'], 'فَاتُورَةٌ')
        self.assertEqual(x['example_evidence'], ['editorial_example_i3rab_reviewed'])

    def test_caused_comprehension_and_quote_boundaries(self):
        a = card(R, 'bayna_print261_right_20261215_764')
        self.assertIn(n('مَفْعُولَيْنِ'), a['grammar'][0])
        self.assertEqual(a['example_evidence'][-1], 'printed_quran_excerpt')
        self.assertEqual(a['source_provenance']['quran_reference'], '21:79')
        b = card(L, 'bayna_print261_left_20261215_771')
        self.assertEqual(b['source_provenance']['quran_references'], ['67:8', '110:2'])
        self.assertEqual(b['example_evidence'], ['printed_quran_excerpt', 'printed_quran_full_verse'])
        c = card('entries.json', 'l2u02_016')
        self.assertEqual(c['source_provenance']['quran_references'], ['9:89', '61:12'])
