import json
import unicodedata
import unittest
from pathlib import Path


class Print188RightTest(unittest.TestCase):
    def test_lexical_forms_and_printed_examples(self):
        data = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print188_right_top_20261215.json'
        self.assertIn(f, (data / 'corpus_manifest.json').read_text())
        nets, retina, cub, near = json.loads((data / f).read_text())['entries']
        self.assertEqual(nets['arabic'], n('شَبَكٌ'))
        self.assertEqual(nets['source_provenance']['cross_reference'], n('شَبَكَةٌ'))
        self.assertEqual(retina['arabic'], n('شَبَكِيَّةٌ'))
        self.assertEqual(cub['examples_ar'][0], n('هَلْ رَأَيْتَ الْأَسَدَ مَعَ أَشْبَالِهِ الثَّلَاثَةِ؟'))
        self.assertEqual(near['arabic'], n('شِبْهٌ'))
        rows = json.loads((data / 'entries_level2_09_10.json').read_text())['entries']
        net = next(e for e in rows if e['id'] == 'l2u09_013')
        self.assertEqual(net['source_provenance']['printed_page'], 188)
        self.assertEqual(net['examples_ar'][0], n('كَمْ سَمَكَةً وَجَدْتَ فِي الشَّبَكَةِ؟'))
        self.assertIn(n('شِبَاكٌ'), net['grammar'][0])
        self.assertIn(n('شَبَكَاتٌ'), net['grammar'][0])
        self.assertTrue(any(r.get('printed_glossary_position') == 33 for r in net['book_references']))
