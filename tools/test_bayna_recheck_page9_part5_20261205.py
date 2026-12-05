import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageNinePartFive(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        restored = index('entries_bayna_print09_13_restored_20261119', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (176, "أَرْبَابٌ", "grammar", "ر ب ب"),
            (177, "أَرْبَاحٌ", "antonyms", "خَسَائِرُ"),
            (178, "أَرْبَاعٌ", "grammar", "رُبُعٌ"),
            (None, "أَرْبَعُ", "grammar", "أَرْبَعِ"),
            (179, "أَرْبَعَةٌ", "grammar", "أَرْبَعَةِ"),
            (None, "أَرْبَعَةَ عَشَرَ", "grammar", "عَشْرَةَ"),
            (180, "أَرْبَعُونَ", "grammar", "مُلْحَقٌ"),
            (181, "إِرْثٌ", "additional_meanings_ar", "الثَّقَافِيُّ"),
        ]
        restore_ids = {"أَرْبَعُ": "bayna_print09_13_restored_20261119_006", "أَرْبَعَةَ عَشَرَ": "bayna_print09_13_restored_20261119_007"}
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}'] if n else restored[restore_ids[word]]
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t9/13\tyes\tchecked_2026-12-05\n')
        old = original["bayna_scan_v1_179"]
        self.assertIn("mismatch", str(old.get("visual_verification", {})))
        self.assertIn("mismatch", str(overlay["أَرْبَعَةٌ"].get("visual_verification", {})))
