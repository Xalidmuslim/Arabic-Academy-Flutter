import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print263_right_20261215.json'
L = 'entries_bayna_print263_left_20261215.json'


def read(path):
    return json.loads((DATA / path).read_text())


def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)


def n(text):
    return unicodedata.normalize('NFC', text)


class Print263(unittest.TestCase):
    def test_inventory_and_no_unchecked_hadith_quote(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'قَاءَ'), (L, 'left', 'قَاتِمٌ قَاحِلٌ قَادَ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (263, 268, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
        x = card(R, 'bayna_print263_right_20261215_777')
        self.assertEqual(x['examples_ar'], [n('قَاءَ الْمَرِيضُ مَا أَكَلَ.')])

    def test_cross_column_entry_and_exact_citations(self):
        x = card('entries_adjectives_material_20261025.json', 'ind_adjective_material_20261025_090')
        self.assertEqual(x['source_provenance']['print_continuation_column'], 'left')
        self.assertEqual(x['source_provenance']['printed_headword'], 'الْقَابِلُ')
        self.assertEqual(x['example_evidence'][2], 'printed_quran_excerpt')
        y = card('entries_bayna_textbook_v3u08_20261210.json', 'bayna_textbook_v3u08_046')
        self.assertEqual(y['example_evidence'][2], 'printed_quran_full_verse')
        self.assertEqual(y['source_provenance']['quran_reference'], '86:8')
