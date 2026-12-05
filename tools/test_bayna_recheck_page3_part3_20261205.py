import json
import unittest
import unicodedata
from pathlib import Path

D = Path(__file__).resolve().parents[1] / 'assets/data'
Q = D.parents[1] / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv'


class RecheckPageThreePartThree(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {e[key]: e for e in json.loads((D / (file + '.json')).read_text())['entries']}
        overlay = index('reviewed_articles_v1', 'arabic')
        scan = 'entries_bayna_scan_verified_20261112'
        checked = {r.split('\t')[0] for r in Q.read_text().splitlines() if '\t3/7\t' in r and r.endswith('checked_2026-12-05')}
        for f, id_, word, field, fragment in [
            ('entries_bayna_print03_restored_20261118', 'bayna_print03_restored_20261118_002', 'أَثِيرٌ', 'synonyms', 'الْفَضَاءُ'),
            (scan, 'bayna_scan_v1_037', 'أَثِيمٌ', 'antonyms', 'بَارٌّ'),
            (scan, 'bayna_scan_v1_038', 'أَجَابَ', 'grammar', 'أَجِبْ'),
            (scan, 'bayna_scan_v1_039', 'أَجَادَ', 'antonyms', 'أَسَاءَ'),
            (scan, 'bayna_scan_v1_040', 'أَجَازَ', 'grammar', 'أَجِزْ'),
            (scan, 'bayna_scan_v1_041', 'إِجَازَةٌ', 'synonyms', 'عُطْلَةٌ'),
            (scan, 'bayna_scan_v1_042', 'أَجَانِبُ', 'grammar', 'أَفَاعِلَ'),
            (scan, 'bayna_scan_v1_043', 'إِجْبَارٌ', 'synonyms', 'إِكْرَاهٌ'),
            (scan, 'bayna_scan_v1_044', 'أَجْبَرَ', 'grammar', 'أَجْبِرْ'),
            (scan, 'bayna_scan_v1_045', 'أَجْدَادٌ', 'antonyms', 'أَحْفَادٌ'),
            ('entries', 'l2u06_019', 'أَجْرٌ', 'synonyms', 'أُجْرَةٌ'),
            (scan, 'bayna_scan_v1_046', 'أُجُورٌ', 'grammar', 'فُعُولٍ'),
        ]:
            with self.subTest(id=id_):
                raw = index(f, 'id')[id_]
                self.assertEqual(raw['arabic'], word)
                self.assertIn(fragment, ' '.join(raw[field]))
                self.assertTrue(all(unicodedata.is_normalized('NFC', s) for s in raw['examples_ar']))
                self.assertIn(word, checked)
                if word in overlay:
                    for left, right in [('grammar','grammar'),('synonyms','synonyms'),('antonyms','contrasts'),('examples_ar','examples')]:
                        self.assertEqual(raw[left], [v['ar'] for v in overlay[word][right]])

        plural = index(scan, 'id')['bayna_scan_v1_046']
        proof = plural['visual_verification']
        self.assertEqual(proof['printed_headword'], 'أَجْرٌ')
        self.assertEqual(proof['status'], 'printed_plural_visible_not_separate_headword')
        self.assertEqual(overlay['أُجُورٌ']['visual_verification'], proof)
