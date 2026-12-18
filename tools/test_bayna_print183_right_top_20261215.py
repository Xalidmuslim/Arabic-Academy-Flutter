import json
import unittest
import unicodedata
from pathlib import Path


class Print183RightTopTest(unittest.TestCase):
    def test_hump_and_spike_have_independent_printed_evidence(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print183_right_top_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        hump = next(r for r in json.loads((d/f).read_text())['entries']
                    if r['id'] == 'bayna_print183_20261215_002')
        self.assertEqual(hump['arabic'], n('سَنَامٌ'))
        self.assertIn(n('أَسْنِمَةٌ'), hump['grammar'][0])
        grain = next(r for r in json.loads((d/'entries_editorial_agriculture_20261026.json').read_text())['entries']
                     if r['id'] == 'editorial_agriculture_20261026_065')
        self.assertEqual(grain['source_provenance']['printed_page'], 183)
        self.assertEqual(grain['source_provenance']['quran_reference'], '2:261')
        self.assertEqual(grain['examples_ar'][1], n('فِي كُلِّ سُنْبُلَةٍ مِائَةُ حَبَّةٍ'))
        self.assertEqual(grain['example_evidence'][1], 'printed_quran_excerpt')
        self.assertIn(n('أَمْسَكَ الطِّفْلُ سُنْبُلَةً نَاضِجَةً.'), grain['examples_ar'])
