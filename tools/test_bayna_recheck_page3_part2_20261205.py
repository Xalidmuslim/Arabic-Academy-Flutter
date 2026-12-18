import json
import unittest
import unicodedata
from pathlib import Path

D = Path(__file__).resolve().parents[1] / 'assets/data'
Q = D.parents[1] / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv'


class RecheckPageThreePartTwo(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {e[key]: e for e in json.loads((D / (file + '.json')).read_text())['entries']}
        overlay = index('reviewed_articles_v1', 'arabic')
        scan = 'entries_bayna_scan_verified_20261112'
        checked = {r.split('\t')[0] for r in Q.read_text().splitlines() if '\t3/7\t' in r and r.endswith('checked_2026-12-05')}
        for f, id_, word, field, fragment in [
            (scan, 'bayna_scan_v1_029', 'إِثْرَاءٌ', 'synonyms', 'إِغْنَاءٌ'),
            (scan, 'bayna_scan_v1_030', 'أَثْرَى', 'antonyms', 'اِفْتَقَرَ'),
            (scan, 'bayna_scan_v1_031', 'أَثْقَلُ', 'antonyms', 'أَخَفُّ'),
            ('entries_bayna_print03_restored_20261118', 'bayna_print03_restored_20261118_001', 'إِثْمٌ', 'antonyms', 'بِرٌّ'),
            (scan, 'bayna_scan_v1_033', 'أَثْمَنُ', 'antonyms', 'أَرْخَصُ'),
            (scan, 'bayna_scan_v1_034', 'أَثْنَاءَ', 'synonyms', 'خِلَالَ'),
            (scan, 'bayna_scan_v1_035', 'أَثْنَى', 'antonyms', 'ذَمَّ'),
            (scan, 'bayna_scan_v1_036', 'أَثْوَابٌ', 'grammar', 'أَفْعَالٍ'),
        ]:
            with self.subTest(id=id_):
                raw = index(f, 'id')[id_]
                self.assertEqual(raw['arabic'], word)
                self.assertIn(fragment, ' '.join(raw[field]))
                self.assertTrue(all(unicodedata.is_normalized('NFC', s) for s in raw['examples_ar']))
                self.assertIn(word, checked)
                if word in overlay:
                    for left, right in [('grammar','grammar'),('synonyms','synonyms'),('antonyms','contrasts'),('examples_ar','examples')]:
                        expected = [v['ar'] for v in overlay[word][right]]
                        if id_ == 'bayna_scan_v1_036' and left == 'examples_ar':
                            self.assertTrue(any(
                                r.get('part') == 2 and r.get('chapter') == 9
                                and r.get('printed_glossary_position') == 2
                                for r in raw['book_references']
                            ))
                            self.assertIn('عَرَضَ الْبَائِعُ أَثْوَابًا طَوِيلَةً.', expected)
                            self.assertEqual(len(expected), 2)
                            self.assertEqual(raw['visual_verification']['examples_status'],
                                             'independently_authored_and_i3rab_reviewed')
                        self.assertEqual(raw[left], expected)
