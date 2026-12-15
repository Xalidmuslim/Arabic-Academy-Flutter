import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print268_right_20261215.json'
L = 'entries_bayna_print268_left_20261215.json'


def read(path):
    return json.loads((DATA / path).read_text())


def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)


def n(text):
    return unicodedata.normalize('NFC', text)


class Print268(unittest.TestCase):
    def test_inventory_and_carpenters_tool_variants(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'قَدُمَ قِدَمٌ قُدُّوسٌ قَدِيرٌ'), (L, 'left', 'قَذِرَ قَرْءٌ قُرَّاءٌ قُرْبٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (268, 273, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
        a = card('entries_bayna_textbook_v2u06_20261210.json', 'bayna_textbook_v2u06_049')
        self.assertIn(n('قُدُومٌ'), a['usage_note_ar'])
        self.assertEqual(a['source_provenance']['printed_headword'], n('قَدُّومٌ'))

    def test_polysemy_kept_and_verse_attribution(self):
        a = card(L, 'bayna_print268_left_20261215_819')
        self.assertTrue(all(n(word) in a['meaning_ar'] for word in ('الْحَيْضِ', 'الطُّهْرِ')))
        self.assertEqual(a['source_provenance']['quran_reference'], '2:228')
        b = card('entries_level2_11_12.json', 'l2u11_007')
        self.assertEqual(b['source_provenance']['quran_references'], ['4:82', '47:24'])
