import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageTwelvePartFive(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (256, "أَسْدَلَ", "grammar", "أَسْدِلْ"),
            (257, "أَسْدَى", "grammar", "أَسْدِ"),
            (258, "أَسَرَ", "antonyms", "أَطْلَقَ سَرَاحَهُ"),
            (259, "أَسْرٌ", "antonyms", "إِطْلَاقُ السَّرَاحِ"),
        ]
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}']
                self.assertEqual(raw['arabic'], word)
                import unicodedata
                self.assertIn(unicodedata.normalize("NFC", marker), ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t12/16\tyes\tchecked_2026-12-05\n')
        proof = original["bayna_scan_v1_259"]["visual_verification"]
        self.assertEqual(proof["printed_headword"], "أَسَرَ")
        self.assertEqual(proof["attested_form"], "أَسْرًا")
        self.assertEqual(proof["previous_standalone_attribution"]["printed_headword"], "أُسَر")
        self.assertEqual(proof, overlay["أَسْرٌ"]["visual_verification"])
