import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageElevenPartTwo(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (223, "أَرَامِلُ", "grammar", "أَرْمَلٌ"),
            (224, "إِرْهَاقٌ", "examples_ar", "تُسَبِّبُ"),
            (225, "أَرْهَقَ", "grammar", "مُرْهَقٌ"),
        ]
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t11/15\tyes\tchecked_2026-12-05\n')
        widow = original['bayna_scan_v1_223']
        proof = widow['visual_verification']
        self.assertEqual(proof['status'], 'printed_form_attested_within_article')
        self.assertEqual(proof['printed_headword'], 'أَرْمَل')
        self.assertEqual(proof['attested_form'], widow['arabic'])
        self.assertEqual(proof, overlay[widow['arabic']]['visual_verification'])
        self.assertEqual(widow['source_provenance']['text_status'], proof['status'])
        self.assertEqual(overlay[widow['arabic']]['source_review'], proof['status'])
        self.assertIn('رِجَالٌ', ' '.join(widow['additional_meanings_ar']))
