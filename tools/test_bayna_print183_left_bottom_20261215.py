import json
import unittest
import unicodedata
from pathlib import Path


class Print183LeftBottomTest(unittest.TestCase):
    def test_badness_vowels_and_cross_page_equality_examples(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print183_left_bottom_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        vice, privacy, equal = json.loads((d/f).read_text())['entries']
        self.assertEqual(vice['arabic'], n('سَوْءٌ'))
        self.assertEqual(vice['examples_ar'][1], n('إِنَّهُمْ كَانُوا قَوْمَ سَوْءٍ فَاسِقِينَ'))
        self.assertTrue(privacy['examples_ar'][0].endswith(n('مِنْ سَوْآتِهِمَا')))
        self.assertEqual(equal['source_provenance']['printed_page'], 183)
        self.assertEqual(equal['source_provenance']['example_continuation_printed_page'], 184)
        self.assertEqual(equal['source_provenance']['quran_references'], ['14:21', '28:22'])
        self.assertEqual(equal['examples_ar'][1], n('سَوَاءٌ عَلَيْنَا أَجَزِعْنَا أَمْ صَبَرْنَا'))
        self.assertTrue(equal['examples_ar'][3].startswith(n('قَالَ عَسَى رَبِّي')))
        bad = next(r for r in json.loads((d/'entries_bayna_textbook_v3u06_20261210.json').read_text())['entries']
                   if r['id'] == 'bayna_textbook_v3u06_032')
        self.assertEqual(bad['arabic'], n('سُوءٌ'))
        self.assertEqual(bad['source_provenance']['cross_reference'], n('سَاءَ'))
        self.assertEqual(bad['book_references'][0]['printed_glossary_page'], 174)
