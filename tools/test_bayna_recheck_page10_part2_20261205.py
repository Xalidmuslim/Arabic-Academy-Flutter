import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageTenPartTwo(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (188, "أَرْدِيَةٌ", "grammar", "أَفْعِلَةٍ"),
            (189, "أُرْدِيَّةٌ", "grammar", "يَاءُ النَّسَبِ"),
            (190, "أَرْذَلُ", "antonyms", "أَفْضَلُ"),
            (191, "أَرُزٌّ", "synonyms", "أُرْزٌ"),
            (192, "أَرْزَاقٌ", "synonyms", "رَوَاتِبُ"),
            (193, "إِرْسَالٌ", "antonyms", "اِسْتِلَامٌ"),
        ]
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t10/14\tyes\tchecked_2026-12-05\n')
        rice = index('entries', 'id')['l1u5_008']
        self.assertEqual(rice['arabic'], 'أَرُزٌّ')
        self.assertIn('أُرْزٌ', ' '.join(rice['synonyms']))
        self.assertEqual(rice['examples_ar'], [
            'آكُلُ الْأَرُزَّ مَعَ السَّمَكِ.', 'آكُلُ الْأَرُزَّ وَالْخُبْزَ.',
        ])
        self.assertEqual(rice['example_evidence'], [
            'editorial_example_i3rab_reviewed', 'printed_textbook_example',
        ])
