import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageTenPartSix(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (0, "أَرْطَالٌ", "grammar", "أَرْطَالٍ"),
            (0, "أَرْطَبَ", "antonyms", "جَفَّفَ"),
            (205, "أَرْغِفَةٌ", "synonyms", "رُغْفَانٌ"),
            (206, "أَرْغَمَ", "grammar", "مُرْغَمٌ"),
            (207, "أَرَقٌ", "synonyms", "سُهَادٌ"),
            (208, "أَرِقَ", "synonyms", "تَأَرَّقَ"),
        ]
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = (original[f'bayna_scan_v1_{n:03}'] if n else
                       index('entries_bayna_print09_13_restored_20261119', 'id')
                       [{'أَرْطَالٌ': 'bayna_print09_13_restored_20261119_009',
                         'أَرْطَبَ': 'bayna_print09_13_restored_20261119_010'}[word]])
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t10/14\tyes\tchecked_2026-12-05\n')
