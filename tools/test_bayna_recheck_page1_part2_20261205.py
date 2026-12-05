import json
import unittest
from pathlib import Path

D = Path(__file__).resolve().parents[1] / 'assets/data'


class RecheckPageOnePartTwo(unittest.TestCase):
    def test_scoped_relations_and_five_noun_forms(self):
        def index(file, key):
            return {e[key]: e for e in json.loads((D / file).read_text())['entries']}
        legacy = index('entries.json', 'id')['demo13']
        self.assertIn('غَيْرِ يَاءِ الْمُتَكَلِّمِ', ' '.join(legacy['grammar']))
        self.assertIn('أَبِي طَبِيبٌ.', legacy['examples_ar'])
        self.assertEqual(legacy['arabic'], 'أَبٌ')
        overlay = index('reviewed_articles_v1.json', 'arabic')
        for f, id_, word, fragment in [
            ('entries_bayna_print01_restored_20261118.json', 'bayna_print01_restored_20261118_002', 'آبَاءٌ', 'أَبْنَاءٌ'),
            ('entries_bayna_scan_verified_20261112.json', 'bayna_scan_v1_001', 'أَبَاحَ', 'كَتَمَ'),
            ('entries_bayna_print01_restored_20261118.json', 'bayna_print01_restored_20261118_003', 'إِبَاحَةٌ', 'تَحْرِيمٌ'),
        ]:
            with self.subTest(word=word):
                raw = index(f, 'id')[id_]
                self.assertEqual(raw['arabic'], word)
                self.assertIn(fragment, ' '.join(raw['antonyms']))
                for left, right in [('grammar','grammar'),('synonyms','synonyms'),('antonyms','contrasts'),('examples_ar','examples')]:
                    self.assertEqual(raw[left], [v['ar'] for v in overlay[word][right]])


if __name__ == '__main__':
    unittest.main()
