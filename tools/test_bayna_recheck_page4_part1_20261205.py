import json
import unittest
import unicodedata
from pathlib import Path

D = Path(__file__).resolve().parents[1] / 'assets/data'
Q = D.parents[1] / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv'


class RecheckPageFourPartOne(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {e[key]: e for e in json.loads((D / (file + '.json')).read_text())['entries']}
        overlay = index('reviewed_articles_v1', 'arabic')
        scan = 'entries_bayna_scan_verified_20261112'
        checked = {r.split('\t')[0] for r in Q.read_text().splitlines() if '\t4/8\t' in r and r.endswith('checked_2026-12-05')}
        for f, id_, word, field, fragment in [
            ('entries', 'l1u3_031', 'أَجَّرَ', 'grammar', 'أَجِّرْ'),
            ('entries_verbs_social_20261025', 'editorial_verbs_social_20261025_068', 'أَجَّرَ', 'grammar', 'أَجِّرْ'),
            (scan, 'bayna_scan_v1_048', 'أُجَرَاءُ', 'grammar', 'فُعَلَاءَ'),
            (scan, 'bayna_scan_v1_049', 'إِجْرَاءٌ', 'synonyms', 'خُطْوَةٌ'),
            ('entries_level4_draft_05_06', 'l4draft06_024', 'إِجْرَاءٌ', 'synonyms', 'خُطْوَةٌ'),
            ('entries_daily_society_20261025', 'editorial_daily_society_20261025_057', 'إِجْرَاءٌ', 'synonyms', 'خُطْوَةٌ'),
            ('entries_nouns_community_20261025', 'ind_noun_community_20261026_058', 'إِجْرَاءٌ', 'synonyms', 'خُطْوَةٌ'),
            (scan, 'bayna_scan_v1_050', 'إِجْرَامٌ', 'synonyms', 'جِنَايَةٌ'),
            (scan, 'bayna_scan_v1_051', 'أَجْرَى', 'grammar', 'أَجْرِ'),
            ('entries_verbs_learning_20261025', 'editorial_verbs_learning_20261025_076', 'أَجْرَى', 'grammar', 'أَجْرِ'),
            (scan, 'bayna_scan_v1_052', 'أَجْزَأَ', 'grammar', 'أَجْزِئْ'),
            (scan, 'bayna_scan_v1_053', 'أَجْزَاءٌ', 'antonyms', 'الْكُلُّ'),
            (scan, 'bayna_scan_v1_054', 'أَجْسَامٌ', 'synonyms', 'أَبْدَانٌ'),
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

        self.assertIn('أَجِّرْ', ' '.join(v['ar'] for v in overlay['أَجَّرَ']['grammar']))
        self.assertNotIn('أَجَرَ', checked)
