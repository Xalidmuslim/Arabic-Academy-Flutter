import json
import unittest
import unicodedata
from pathlib import Path

D = Path(__file__).resolve().parents[1] / 'assets/data'
Q = D.parents[1] / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv'


class RecheckPageOnePartFour(unittest.TestCase):
    def test_completed_articles_keep_ids_and_scope(self):
        def index(file, key):
            return {e[key]: e for e in json.loads((D / (file + '.json')).read_text())['entries']}
        overlay = index('reviewed_articles_v1', 'arabic')
        restored = 'entries_bayna_print01_restored_20261118'
        scan = 'entries_bayna_scan_verified_20261112'
        for f, id_, word, field, fragment in [
            ('entries_level2_11_12', 'l2u12_018', 'إِبْدَاعٌ', 'synonyms', 'اِبْتِكَارٌ'),
            ('entries_level3_05_06', 'l3u06_010', 'إِبْدَاعٌ', 'synonyms', 'اِبْتِكَارٌ'),
            (restored, 'bayna_print01_restored_20261118_011', 'أَبْدَانٌ', 'synonyms', 'أَجْسَامٌ'),
            (scan, 'bayna_scan_v1_002', 'أَبْدَعَ', 'synonyms', 'اِبْتَكَرَ'),
            (scan, 'bayna_scan_v1_003', 'أَبْدَى', 'grammar', 'أَبْدِ'),
            (restored, 'bayna_print01_restored_20261118_012', 'إِبَرٌ', 'grammar', 'فِعَلٍ'),
            ('entries_practical_textiles_20261025', 'editorial_textiles_20261025_009', 'إِبْرَةٌ', 'additional_meanings_ar', 'النَّحْلَةِ'),
            ('entries_nouns_health_20261025', 'ind_noun_health_20261025_025', 'إِبْرَةٌ', 'additional_meanings_ar', 'النَّحْلَةِ'),
            (restored, 'bayna_print01_restored_20261118_013', 'أَبْرَدَ', 'antonyms', 'سَخَّنَ'),
            (restored, 'bayna_print01_restored_20261118_014', 'أَبْرَزَ', 'antonyms', 'أَخْفَى'),
        ]:
            with self.subTest(id=id_):
                raw = index(f, 'id')[id_]
                self.assertEqual(raw['arabic'], word)
                self.assertIn(fragment, ' '.join(raw[field]))
                self.assertTrue(all(unicodedata.is_normalized('NFC', s) for s in raw['examples_ar']))
                if word in overlay:
                    for left, right in [('grammar','grammar'),('synonyms','synonyms'),('antonyms','contrasts'),('examples_ar','examples')]:
                        self.assertEqual(raw[left], [v['ar'] for v in overlay[word][right]])
        page_one = [r.split('\t') for r in Q.read_text().splitlines() if '\t1/5\t' in r]
        self.assertEqual(len(page_one), 21)
        self.assertTrue(all(r[-1] == 'checked_2026-12-05' for r in page_one))
