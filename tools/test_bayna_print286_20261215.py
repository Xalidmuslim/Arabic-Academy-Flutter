import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print286_right_20261215.json'
L = 'entries_bayna_print286_left_20261215.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize('NFC', text)





class Print286(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'كَفِيفٌ كَفِيلٌ كَلَّ كَلَّا كِلَابٌ كَلَامٌ'), (L, 'left', 'كَلِفَ كُلْفَةٌ كَلَّمَ كُلًى كَلِيلٌ كُمَّثْرَى')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (286, 291, column))
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
    def test_distinct_forms_and_two_parallel_locations(self):
        a = card('entries.json', 'l1u7_014')
        b = card('entries.json', 'l1u15_013')
        self.assertNotEqual(n(a['arabic']), n(b['arabic']))
        self.assertIn(n('الْجَامِعَةِ'), a['meaning_ar'])
        self.assertIn(n('عُضْوُ الْجِسْمِ'), ' '.join(a['grammar']))
        self.assertEqual(a['source_provenance']['pdf_page'], 291)
        ref, = (r for r in a['book_references'] if r.get('printed_glossary_position') == 30
                and r.get('book') == 1 and r.get('chapter') == 7)
        self.assertEqual(ref['pdf_lesson_page'], 188)
        self.assertEqual(ref['verified_lesson_phrase'], n('فِي أَيِّ كُلِّيَّةٍ تَدْرُسِينَ؟'))
        self.assertTrue(any('niddk.nih.gov' in url for url in b['sources']))
        c = card('entries_bayna_textbook_v1u16_20261209.json', 'bayna_textbook_v1u16_035')
        self.assertEqual(c['source_provenance']['parallel_quran_reference'], '7:160')
