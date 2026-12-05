import json
import unittest
import unicodedata
from pathlib import Path

D = Path(__file__).resolve().parents[1] / 'assets/data'
Q = D.parents[1] / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv'


class RecheckPageTwoPartOne(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {e[key]: e for e in json.loads((D / (file + '.json')).read_text())['entries']}
        overlay = index('reviewed_articles_v1', 'arabic')
        restored = 'entries_bayna_print02_restored_20261118'
        scan = 'entries_bayna_scan_verified_20261112'
        checked = {r.split('\t')[0] for r in Q.read_text().splitlines() if '\t2/6\t' in r and r.endswith('checked_2026-12-05')}
        for f, id_, word, field, fragment in [
            (restored, 'bayna_print02_restored_20261118_001', 'أَبْرَصُ', 'synonyms', 'مُصَابٌ بِالْبَرَصِ'),
            (scan, 'bayna_scan_v1_020', 'أَبْرِيَاءُ', 'antonyms', 'مُذْنِبُونَ'),
            (scan, 'bayna_scan_v1_013', 'إِبْرِيقٌ', 'grammar', 'مُنْتَهَى الْجُمُوعِ'),
            ('entries_daily_food_20261025', 'editorial_daily_food_20261025_039', 'إِبْرِيقٌ', 'grammar', 'مُنْتَهَى الْجُمُوعِ'),
            (scan, 'bayna_scan_v1_005', 'أَبْصَرَ', 'synonyms', 'رَأَى'),
            (restored, 'bayna_print02_restored_20261118_002', 'إِبْطٌ', 'grammar', 'أَفْعَالٍ'),
            (scan, 'bayna_scan_v1_006', 'أَبْطَأَ', 'antonyms', 'أَسْرَعَ'),
            (scan, 'bayna_scan_v1_019', 'أَبْطَالٌ', 'synonyms', 'شُجْعَانٌ'),
            (restored, 'bayna_print02_restored_20261118_003', 'أَبْعَدُ', 'antonyms', 'أَقْرَبُ'),
        ]:
            with self.subTest(id=id_):
                raw = index(f, 'id')[id_]
                self.assertEqual(raw['arabic'], word)
                self.assertIn(fragment, ' '.join(raw[field]))
                self.assertTrue(all(unicodedata.is_normalized('NFC', s) for s in raw['examples_ar']))
                self.assertIn(word, checked)
                if f != 'entries_daily_food_20261025':
                    for left, right in [('grammar','grammar'),('synonyms','synonyms'),('antonyms','contrasts'),('examples_ar','examples')]:
                        self.assertEqual(raw[left], [v['ar'] for v in overlay[word][right]])
