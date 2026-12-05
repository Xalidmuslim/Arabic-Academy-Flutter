import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageFifteenPartSeven(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        import unicodedata
        nfc = lambda s: unicodedata.normalize("NFC", s)
        for key, word, field, marker in (
            (341, "أَصَابَ", "grammar", "أَصِبْ"),
            (342, "إِصَابَةٌ", "grammar", "إِصَابَاتٌ"),
            (343, "أَصَابِعُ", "grammar", "أَفَاعِلُ"),
            (344, "أَصْبَحَ", "antonyms", "أَمْسَى"),
        ):
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{key:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(nfc(marker), ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t15/19\tyes\tchecked_2026-12-05\n')
