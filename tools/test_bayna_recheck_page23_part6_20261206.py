import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageTwentyThreePartSix(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        import unicodedata
        nfc = lambda s: unicodedata.normalize("NFC", s)
        for key, word, field, marker in (
            (494, 'أَغْيَرُ', 'antonyms', 'أَقَلُّ غَيْرَةً'),
            (495, 'أُفٍّ', 'grammar', 'التَّنْوِينُ'),
            (496, 'أَفْئِدَةٌ', 'synonyms', 'قُلُوبٌ'),
            (497, 'أَفَادَ', 'grammar', 'أَفِدْ'),
            (498, 'أَفَاضَ', 'antonyms', 'أَوْجَزَ'),
            (499, 'أَفَاعٍ', 'grammar', 'مُنْتَهَى الْجُمُوعِ'),
            (500, 'أَفَاقَ', 'additional_meanings_ar', 'السُّكْرُ'),
        ):
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{key:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(nfc(marker), raw[field] if isinstance(raw[field], str) else ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t23/27\tyes\tchecked_2026-12-06\n')

        expected_printed = {494: 2, 495: 2, 496: 0, 497: 2, 498: 3, 499: 0, 500: 2}
        for key, count in expected_printed.items():
            raw = original[f'bayna_scan_v1_{key:03}']
            with self.subTest(lemma=raw['arabic']):
                spans = overlay[raw['arabic']]['examples']
                self.assertEqual([i for i, row in enumerate(spans)
                                  if row.get('provenance') == 'printed_source_example'],
                                 list(range(count)))
        textbooks = index('entries', 'id')
        for key, chapter in [('l1u12_019', 12), ('l1u14_023', 14)]:
            row = textbooks[key]
            self.assertEqual(row['book_reference']['chapter'], chapter)
            self.assertFalse(row['sources'])
