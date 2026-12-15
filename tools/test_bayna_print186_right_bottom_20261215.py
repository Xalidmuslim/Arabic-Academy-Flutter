import json
import unittest
import unicodedata
from pathlib import Path


class Print186RightBottomTest(unittest.TestCase):
    def test_existing_entries_and_column_continuation(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print186_right_bottom_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        def row(file, id):
            return next(e for e in json.loads((d/file).read_text())['entries'] if e['id'] == id)
        rumor = row('entries_nouns_community_20261025.json','ind_noun_community_20261026_138')
        self.assertEqual(rumor['examples_ar'][0], n('كَانَ شُرْبُ الْخَمْرِ شَائِعًا قَبْلَ الْإِسْلَامِ.'))
        self.assertIn(n('إِشَاعَةٌ'), rumor['synonyms'][0])
        self.assertEqual(row(f,'bayna_print186_20261215_006')['arabic'], n('شَائِقٌ'))
        youth = row('entries_level2_11_12.json','l2u12_002')
        self.assertEqual(youth['source_provenance']['example_continuation_column'], 'left')
        self.assertTrue(youth['examples_ar'][0].endswith(n('مِنْ أُمُورٍ غَيْرِ طَيِّبَةٍ.')))
