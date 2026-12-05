import json
import unittest
import unicodedata
from pathlib import Path

D = Path(__file__).resolve().parents[1] / 'assets/data'
Q = D.parents[1] / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv'


class RecheckPageThreePartOne(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {e[key]: e for e in json.loads((D / (file + '.json')).read_text())['entries']}
        overlay = index('reviewed_articles_v1', 'arabic')
        scan = 'entries_bayna_scan_verified_20261112'
        checked = {r.split('\t')[0] for r in Q.read_text().splitlines() if '\t3/7\t' in r and r.endswith('checked_2026-12-05')}
        for f, id_, word, field, fragment in [
            (scan, 'bayna_scan_v1_021', 'أَثَاثٌ', 'synonyms', 'مَتَاعُ الْبَيْتِ'),
            ('entries', 'l1u3_012', 'أَثَاثٌ', 'grammar', 'فَعَالٍ'),
            (scan, 'bayna_scan_v1_022', 'آثَارٌ', 'grammar', 'أَفْعَالٍ'),
            (scan, 'bayna_scan_v1_023', 'أَثَارَ', 'synonyms', 'حَرَثَ'),
            (scan, 'bayna_scan_v1_024', 'إِثَارَةٌ', 'synonyms', 'حَرْثٌ'),
            (scan, 'bayna_scan_v1_025', 'أَثْبَتَ', 'antonyms', 'نَفَى'),
            ('entries_level2_13_14', 'l2u14_038', 'أَثْبَتَ', 'antonyms', 'نَفَى'),
            (scan, 'bayna_scan_v1_026', 'آثَرَ', 'grammar', 'آثِرْ'),
            (scan, 'bayna_scan_v1_027', 'أَثَرٌ', 'synonyms', 'نَتِيجَةٌ'),
            ('entries_level4_draft_07_08', 'l4draft08_005', 'أَثَرٌ', 'grammar', 'فَعَلٍ'),
            ('entries_semantic_disambiguation_20261025', 'semantic_polysemy_20261025_031', 'أَثَرٌ', 'grammar', 'فَعَلٍ'),
            ('entries_daily_travel_20261025', 'editorial_daily_travel_20261025_043', 'أَثَرٌ', 'grammar', 'فَعَلٍ'),
            (scan, 'bayna_scan_v1_028', 'أَثَّرَ', 'grammar', 'أَثِّرْ'),
            ('entries_level2_09_10', 'l2u09_027', 'أَثَّرَ', 'grammar', 'أَثِّرْ'),
        ]:
            with self.subTest(id=id_):
                raw = index(f, 'id')[id_]
                self.assertEqual(raw['arabic'], word)
                self.assertIn(fragment, ' '.join(raw[field]))
                self.assertTrue(all(unicodedata.is_normalized('NFC', s) for s in raw['examples_ar']))
                self.assertIn(word, checked)
                if f == scan:
                    for left, right in [('grammar','grammar'),('synonyms','synonyms'),('antonyms','contrasts'),('examples_ar','examples')]:
                        self.assertEqual(raw[left], [v['ar'] for v in overlay[word][right]])
