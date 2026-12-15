import json
import unittest
import unicodedata
from pathlib import Path


class Print187RightMiddleTest(unittest.TestCase):
    def test_examples_boundaries_and_stable_textbook_ids(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print187_right_middle_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        spread, poet = json.loads((d/f).read_text())['entries']
        self.assertEqual(spread['arabic'], n('شَاعَ'))
        self.assertEqual(poet['examples_ar'][0], n('وَمَا هُوَ بِقَوْلِ شَاعِرٍ قَلِيلًا مَا تُؤْمِنُونَ'))
        def row(file, id):
            return next(e for e in json.loads((d/file).read_text())['entries'] if e['id'] == id)
        fact = row('entries_bayna_textbook_v3u16_20261208.json','bayna_textbook_v3u16_036')
        self.assertEqual(fact['source_provenance']['printed_page'], 187)
        self.assertIn(n('الشَّوْكَةُ الطِّفْلَ'), fact['examples_ar'][0])
        grat = row('entries_bayna_textbook_v3u08_20261210.json','bayna_textbook_v3u08_031')
        self.assertEqual(grat['source_provenance']['quran_reference'], '76:3')
        self.assertTrue(grat['examples_ar'][1].endswith(n('وَإِمَّا كَفُورًا')))
