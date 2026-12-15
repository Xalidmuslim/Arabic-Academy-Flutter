import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print265_right_20261215.json'
L = 'entries_bayna_print265_left_20261215.json'


def read(path):
    return json.loads((DATA / path).read_text())


def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)


def n(text):
    return unicodedata.normalize('NFC', text)


class Print265(unittest.TestCase):
    def test_inventory_and_hadith_distinction(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'قَاطَعَ قَاعٌ قَاعَةٌ قَافِلَةٌ'), (L, 'left', 'قَامَةٌ قَانِعٌ قَاهِرٌ قَاوَمَ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (265, 270, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
        a = card(R, 'bayna_print265_right_20261215_786')
        self.assertIn(n('مُقَاطِعٌ'), a['grammar'][0])
        self.assertEqual(a['example_evidence'][2], 'printed_hadith_wording_attested')

    def test_verse_boundary_and_cross_page_continuation(self):
        a = card('entries.json', 'level1_topic1_038')
        self.assertEqual(a['source_provenance']['print_continuation_column'], 'left')
        self.assertEqual(a['source_provenance']['quran_references'], ['2:30', '2:8', '112:1'])
        self.assertEqual(a['example_evidence'][1:4], ['printed_quran_full_verse'] * 3)
        b = card('entries_bayna_textbook_v4u04_20261211.json', 'bayna_textbook_v4u04_032')
        self.assertEqual(b['source_provenance']['print_continuation_pdf_page'], 271)
        self.assertEqual(b['examples_ar'][0], n('الصَّلَاةُ فِي مَسْجِدِ قُبَاءٍ كَعُمْرَةٍ'))
