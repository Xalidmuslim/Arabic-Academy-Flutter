import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print270_right_20261215.json'
L = 'entries_bayna_print270_left_20261215.json'


def read(path):
    return json.loads((DATA / path).read_text())


def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)


def n(text):
    return unicodedata.normalize('NFC', text)


class Print270(unittest.TestCase):
    def test_inventory_and_plural_pairs(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'قَرَعَ قَرَنَ قُرُودٌ قُرُوشٌ قَرَوِيٌّ قَرَى قُرًى'), (L, 'left', 'قُرَيْشٌ قَرِينٌ قَزَمٌ قَسَمَ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (270, 275, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
        a = card('entries_bayna_textbook_v3u14_20261207.json', 'bayna_textbook_v3u14_059')
        self.assertEqual(a['source_provenance']['cross_reference'], 'قَرْنٌ')
        self.assertEqual(a['arabic'], 'قُرُونٌ')

    def test_verse_scope_and_split_division(self):
        a = card('entries_nouns_time_planning_20261026.json', 'editorial_time_20261026_013')
        self.assertEqual(a['source_provenance']['quran_reference'], '20:51')
        self.assertEqual(a['example_evidence'][3], 'printed_quran_full_verse')
        b = card('entries_bayna_textbook_v4u04_20261211.json', 'bayna_textbook_v4u04_036')
        self.assertEqual(b['source_provenance']['cross_reference'], 'قَسَمَ')
