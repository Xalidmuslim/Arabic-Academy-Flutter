import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print264_right_20261215.json'
L = 'entries_bayna_print264_left_20261215.json'


def read(path):
    return json.loads((DATA / path).read_text())


def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)


def n(text):
    return unicodedata.normalize('NFC', text)


class Print264(unittest.TestCase):
    def test_inventory_and_cross_column(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'قَارِسٌ قَارُورَةٌ'), (L, 'left', 'قَاسَى قَاصٌّ قَاصِرٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (264, 269, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
        a = card(R, 'bayna_print264_right_20261215_782')
        self.assertEqual(a['source_provenance']['print_continuation_column'], 'left')
        self.assertEqual(a['example_evidence'][1], 'printed_quran_full_verse')

    def test_hadith_variants_and_title(self):
        a = card('entries_level3_01_02.json', 'l3u01_010')
        self.assertEqual(a['source_provenance']['hadith_reference'], 'Sunan an-Nasa’i 926 (excerpt)')
        self.assertIn(n('إِذَا أَمَّنَ الْقَارِئُ فَأَمِّنُوا'), a['examples_ar'])
        b = card('entries.json', 'l2u06_015')
        self.assertIn(n('حَكَمٌ'), b['source_provenance']['hadith_variant_note'])
        self.assertEqual(b['arabic'], 'قَاضٍ')
