import json
import unittest
from pathlib import Path

D = Path(__file__).resolve().parents[1] / 'assets/data'


class RecheckPageOnePartThree(unittest.TestCase):
    def test_eight_articles_relations_and_forms_are_mirrored(self):
        def index(file, key):
            return {e[key]: e for e in json.loads((D / file).read_text())['entries']}
        overlay = index('reviewed_articles_v1.json', 'arabic')
        for f, id_, word, field, fragment in [
            ('entries_bayna_print01_restored_20261118.json', 'bayna_print01_restored_20261118_004', 'أَبَادَ', 'antonyms', 'أَبْقَى'),
            ('entries_bayna_print01_restored_20261118.json', 'bayna_print01_restored_20261118_005', 'آبَارٌ', 'grammar', 'أَبْآرٌ'),
            ('entries_bayna_print01_restored_20261118.json', 'bayna_print01_restored_20261118_006', 'أَبَارِيقُ', 'grammar', 'أَفَاعِيلَ'),
            ('entries_bayna_print01_restored_20261118.json', 'bayna_print01_restored_20261118_007', 'أَبَالِسَةٌ', 'grammar', 'تَاءٌ مَرْبُوطَةٌ'),
            ('entries_bayna_print01_restored_20261118.json', 'bayna_print01_restored_20261118_008', 'أَبْجَدِيَّةٌ', 'grammar', 'مَصْدَرٌ صِنَاعِيٌّ'),
            ('entries_bayna_print01_restored_20261118.json', 'bayna_print01_restored_20261118_009', 'أَبْحَاثٌ', 'synonyms', 'دِرَاسَاتٌ'),
            ('entries_bayna_print01_restored_20261118.json', 'bayna_print01_restored_20261118_010', 'أَبَدًا', 'antonyms', 'مُؤَقَّتًا'),
            ('entries_bayna_scan_verified_20261112.json', 'bayna_scan_v1_004', 'أَبْحَرَ', 'antonyms', 'رَسَتِ'),
        ]:
            with self.subTest(word=word):
                raw = index(f, 'id')[id_]
                self.assertEqual(raw['arabic'], word)
                self.assertIn(fragment, ' '.join(raw[field]))
                for left, right in [('grammar','grammar'),('synonyms','synonyms'),('antonyms','contrasts'),('examples_ar','examples')]:
                    self.assertEqual(raw[left], [v['ar'] for v in overlay[word][right]])


if __name__ == '__main__':
    unittest.main()
