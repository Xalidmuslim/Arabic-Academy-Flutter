import json
from pathlib import Path
import unittest
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageFourPartTwo(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}

        scan = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (55, 'أَجْلٌ', 'examples_ar', 'مِنْ أَجْلِ'),
            (56, 'أَجَّلَ', 'grammar', 'أَجِّلْ'),
            (57, 'إِجْلَالٌ', 'synonyms', 'تَعْظِيمٌ'),
            (58, 'إِجْمَاعٌ', 'antonyms', 'خِلَافٌ'),
            (59, 'أَجْمَعَ', 'additional_meanings_ar', 'أَحْكَمَ'),
            (60, 'أَجْمَلُ', 'antonyms', 'أَقْبَحُ'),
            (61, 'أَجْنَبِيٌّ', 'additional_meanings_ar', 'الْمَحَارِمِ'),
            (62, 'أَجِنَّةٌ', 'grammar', 'أَفْعِلَةٍ'),
            (63, 'أَجْنِحَةٌ', 'examples_ar', 'جَنَاحَيْهِ'),
            (64, 'إِجْهَادٌ', 'synonyms', 'إِرْهَاقٌ'),
            (65, 'أَجْهَدَ', 'grammar', 'أَجْهِدْ'),
            (66, 'أَجْهِزَةٌ', 'grammar', 'جِهَازٌ'),
        ]
        for n, word, field, fragment in expected:
            with self.subTest(word=word):
                raw = scan[f'bayna_scan_v1_{n:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(fragment, ' '.join(raw[field]))
                self.assertEqual(raw['grammar'], [r['ar'] for r in overlay[word]['grammar']])
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertTrue(all(unicodedata.is_normalized('NFC', s) for s in raw['examples_ar']))
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t4/8\tyes\tchecked_2026-12-05\n')
        alias = index('entries_level4_draft_05_06', 'id')['l4draft05_016']
        self.assertIn('إِرْهَاقٌ', ' '.join(alias['synonyms']))
        self.assertIn('يَحْتَاجُ الشَّخْصُ إِلَى الرَّاحَةِ بَعْدَ الْإِجْهَادِ.', alias['examples_ar'])
        self.assertNotIn('حَانَ أَجْلُ', ' '.join(scan['bayna_scan_v1_055']['examples_ar']))
        self.assertRegex(ledger, r'أَجَرَ\t[^\n]*\t\tyes\tchecked_2026-12-06')
