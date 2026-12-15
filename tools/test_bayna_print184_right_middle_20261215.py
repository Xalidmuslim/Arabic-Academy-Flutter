import json
import unittest
import unicodedata
from pathlib import Path


class Print184RightMiddleTest(unittest.TestCase):
    def test_sariyah_plural_and_independent_siwak_witnesses(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print184_right_middle_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        pole, blacken = json.loads((d/f).read_text())['entries']
        self.assertEqual(pole['arabic'], n('سَوَارٍ'))
        self.assertEqual(pole['source_provenance']['cross_reference'], n('سَارِيَةٌ'))
        self.assertEqual(pole['source_provenance']['printed_definite'], n('السَّوَارِي'))
        self.assertEqual(blacken['arabic'], n('سَوَّدَ'))
        self.assertIn(n('سَوَّدْتُ الرِّسَالَةَ'), blacken['examples_ar'][1])
        def row(file, id):
            return next(e for e in json.loads((d/file).read_text())['entries'] if e['id'] == id)
        stick = row('entries_bayna_textbook_v4u10_20261211.json','bayna_textbook_v4u10_022')
        self.assertEqual(stick['example_evidence'][:2], ['printed_hadith_excerpt']*2)
        self.assertTrue(stick['examples_ar'][0].endswith(n('عِنْدَ كُلِّ صَلَاةٍ.')))
        self.assertEqual(stick['book_references'][0]['printed_glossary_page'], 434)
        black = row('entries_bayna_textbook_v1u11_20261209.json','bayna_textbook_v1u11_023')
        self.assertEqual(black['source_provenance']['cross_reference'], n('أَسْوَدُ'))
        self.assertNotIn('printed_source_example', black['example_evidence'])
