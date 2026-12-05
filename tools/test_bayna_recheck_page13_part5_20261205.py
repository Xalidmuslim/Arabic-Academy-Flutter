import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageThirteenPartFive(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        import unicodedata
        nfc = lambda s: unicodedata.normalize("NFC", s)
        expected = (
            (279, 'أَسْلِحَةٌ', 'grammar', 'يُذَكَّرُ وَيُؤَنَّثُ'),
            (280, 'أَسْلَمَ', 'grammar', 'أَسْلِمْ'),
        )
        for key, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{key:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(nfc(marker), ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t13/17\tyes\tchecked_2026-12-05\n')
        examples = overlay['أَسْلَمَ']['examples']
        self.assertIn(nfc('بَلَى مَنْ أَسْلَمَ وَجْهَهُ لِلَّهِ'), ' '.join(x['ar'] for x in examples if x.get('provenance') == 'printed_source_example'))
        self.assertEqual(index('entries','id')['l1u16_013']['arabic'], 'أَسْلَمَ')
