import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageEightPartOne(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        restored = index('entries_bayna_print04_08_restored_20261118', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (134, 'إِخْلَاصٌ', 'additional_meanings_ar', 'كَلِمَةُ الْإِخْلَاصِ'),
            (135, 'أَخْلَاقٌ', 'grammar', 'خُلُقٌ'),
            (136, 'أَخَوَاتٌ', 'grammar', 'يُنْصَبُ بِالْكَسْرَةِ'),
            (137, 'أَخْوَالٌ', 'synonyms', 'خُؤُولٌ'),
            (138, 'إِخْوَانٌ', 'synonyms', 'إِخْوَةٌ'),
            (139, 'أُخُوَّةٌ', 'grammar', 'فُعُولَةٍ'),
            (140, 'إِخْوَةٌ', 'grammar', 'فِعْلَةٍ'),
            (None, 'آخَى', 'grammar', 'آخِ'),
        ]
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}'] if n else restored['bayna_print04_08_restored_20261118_009']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t8/12\tyes\tchecked_2026-12-05\n')
        self.assertIn('خُلُقٌ', ' '.join(index('entries_level2_11_12','id')['l2u11_022']['grammar']))
        self.assertIn('رِيَاءٌ', ' '.join(index('entries_level3_15_16','id')['l3u15_007']['antonyms']))
