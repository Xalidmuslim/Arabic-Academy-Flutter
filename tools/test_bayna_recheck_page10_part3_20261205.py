import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageTenPartThree(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (194, "أَرْسُغٌ", "synonyms", "أَرْسَاغٌ"),
            (195, "أَرْسَلَ", "additional_meanings_ar", "إِذَاعِيًّا"),
            (0, "أَرْسُنٌ", "synonyms", "أَزِمَّةٌ"),
            (196, "إِرْشَادٌ", "antonyms", "تَضْلِيلٌ"),
            (197, "أَرْشَدَ", "grammar", "مُرْشَدٌ"),
        ]
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = (original[f'bayna_scan_v1_{n:03}'] if n else
                       index('entries_bayna_print09_13_restored_20261119', 'id')
                       ['bayna_print09_13_restored_20261119_008'])
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t10/14\tyes\tchecked_2026-12-05\n')
        self.assertIn("بَثُّ", ' '.join(original['bayna_scan_v1_193']['additional_meanings_ar']))
        self.assertIn("مُرْشَدٌ", ' '.join(index('entries_verbs_learning_20261025', 'id')
                                            ['editorial_verbs_learning_20261025_033']['grammar']))
