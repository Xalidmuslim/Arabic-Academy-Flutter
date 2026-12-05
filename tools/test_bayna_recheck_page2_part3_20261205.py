import json
import unittest
import unicodedata
from pathlib import Path

D = Path(__file__).resolve().parents[1] / 'assets/data'
Q = D.parents[1] / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv'


class RecheckPageTwoPartThree(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {e[key]: e for e in json.loads((D / (file + '.json')).read_text())['entries']}
        overlay = index('reviewed_articles_v1', 'arabic')
        restored = 'entries_bayna_print02_restored_20261118'
        scan = 'entries_bayna_scan_verified_20261112'
        checked = {r.split('\t')[0] for r in Q.read_text().splitlines() if '\t2/6\t' in r and r.endswith('checked_2026-12-05')}
        for f, id_, word, field, fragment in [
            (scan, 'bayna_scan_v1_009', 'أَبَى', 'antonyms', 'قَبِلَ'),
            (scan, 'bayna_scan_v1_018', 'أَبْيَاتٌ', 'grammar', 'أَفْعَالٍ'),
            (scan, 'bayna_scan_v1_012', 'أَبْيَضُ', 'antonyms', 'أَسْوَدُ'),
            ('entries', 'l1u9_027', 'أَبْيَضُ', 'antonyms', 'أَسْوَدُ'),
            (restored, 'bayna_print02_restored_20261118_007', 'آتٍ', 'synonyms', 'مُقْبِلٌ'),
            (restored, 'bayna_print02_restored_20261118_008', 'أَتْبَاعٌ', 'grammar', 'أَفْعَالٍ'),
            (restored, 'bayna_print02_restored_20261118_009', 'إِتْقَانٌ', 'synonyms', 'إِحْكَامٌ'),
            (scan, 'bayna_scan_v1_010', 'أَتْقَنَ', 'antonyms', 'أَسَاءَ'),
            ('entries_verbs_learning_20261025', 'editorial_verbs_learning_20261025_089', 'أَتْقَنَ', 'antonyms', 'أَسَاءَ'),
            (restored, 'bayna_print02_restored_20261118_010', 'أَتْقَى', 'grammar', 'التَّذْكِيرَ'),
            (restored, 'bayna_print02_restored_20261118_011', 'أَتْقِيَاءُ', 'antonyms', 'فُجَّارٌ'),
            (scan, 'bayna_scan_v1_011', 'أَتَى', 'antonyms', 'ذَهَبَ'),
            (restored, 'bayna_print02_restored_20261118_012', 'أَثَابَ', 'grammar', 'أَثِبْ'),
        ]:
            with self.subTest(id=id_):
                raw = index(f, 'id')[id_]
                self.assertEqual(raw['arabic'], word)
                self.assertIn(fragment, ' '.join(raw[field]))
                self.assertTrue(all(unicodedata.is_normalized('NFC', s) for s in raw['examples_ar']))
                self.assertIn(word, checked)
                if f not in {'entries', 'entries_verbs_learning_20261025'}:
                    for left, right in [('grammar','grammar'),('synonyms','synonyms'),('antonyms','contrasts'),('examples_ar','examples')]:
                        self.assertEqual(raw[left], [v['ar'] for v in overlay[word][right]])
