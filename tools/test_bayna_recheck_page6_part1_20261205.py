import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageSixPartOne(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (85, 'أَحْزَابٌ', 'grammar', 'أَفْعَالٍ'),
            (86, 'أَحْزَانٌ', 'antonyms', 'أَفْرَاحٌ'),
            (87, 'أَحْزَنَ', 'grammar', 'أَحْزِنْ'),
            (88, 'أَحَسَّ', 'additional_meanings_ar', 'أَدْرَكَ'),
            (89, 'إِحْسَانٌ', 'antonyms', 'إِسَاءَةٌ'),
            (90, 'أَحْسَنَ', 'additional_meanings_ar', 'أَتْقَنَ'),
            (91, 'أَحْشَمَ', 'additional_meanings_ar', 'أَغْضَبَ'),
            (92, 'إِحْصَاءٌ', 'additional_meanings_ar', 'الْبَيَانَاتِ'),
            (93, 'أَحْصَى', 'grammar', 'أَحْصِ'),
        ]
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                self.assertEqual(raw['examples_ar'], [r['ar'] for r in overlay[word]['examples']])
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t6/10\tyes\tchecked_2026-12-05\n')
        for file, id_, marker in [
            ('entries_level2_11_12','l2u11_025','إِسَاءَةٌ'),
            ('entries_level4_draft_01_02','l4draft01_016','تَعْدَادٌ'),
            ('entries_nouns_education_20261025','ind_noun_education_20261025_087','تَعْدَادٌ'),
        ]:
            self.assertIn(marker, ' '.join(index(file,'id')[id_]['synonyms' if marker=='تَعْدَادٌ' else 'antonyms']))
