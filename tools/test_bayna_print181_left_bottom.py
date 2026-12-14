import json
import unittest
import unicodedata
from pathlib import Path


class Print181LeftBottomTest(unittest.TestCase):
    def test_headwords_and_existing_fertilizer_id(self):
        D = Path('assets/data')
        norm = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print181_left_bottom_20261215.json'
        self.assertIn(f, (D/'corpus_manifest.json').read_text())
        traits, = json.loads((D/f).read_text())['entries']
        self.assertEqual(norm('سِمَاتٌ'), traits['arabic'])
        self.assertIn(norm('خُلُقِيَّةٌ وَخَلْقِيَّةٌ'), traits['examples_ar'][0])
        env = json.loads((D/'entries_nouns_environment_20261025.json').read_text())['entries']
        fertilizer = next(e for e in env if e['id']=='ind_noun_environment_20261026_110')
        self.assertEqual(fertilizer['source_provenance']['print_segment'], 'left_bottom')
        self.assertEqual(fertilizer['examples_ar'][0], norm('زَادَتْ كَمِّيَّةُ الْمَحَاصِيلِ بَعْدَ اسْتِعْمَالِ الْأَسْمِدَةِ.'))
        second = json.loads((D/'entries_editorial_agriculture_20261026.json').read_text())['entries']
        self.assertTrue(any(e['id']=='editorial_agriculture_20261026_018' for e in second))
