import json
from pathlib import Path
import unicodedata as u
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)

class Print345LeftMiddle(unittest.TestCase):
    def test_banana_group_and_financial_ability(self):
        a,b=rows('entries_bayna_print345_left_middle_20261217.json')
        self.assertEqual((a['arabic'],b['arabic']),('مَوْزَةٌ','مُوسِرٌ'))
        self.assertIn('مَوْزَاتٌ',a['grammar'][0])
        self.assertEqual(b['source_provenance']['printed_image_caption_contrast'][1], 'فَقِيرٌ')
        self.assertTrue(any(x.startswith('مُعْسِرٌ') for x in b['antonyms']))

    def test_resource_hadith_scope_and_actual_season_gloss(self):
        for f,i in [('entries_level2_13_14.json','l2u13_012'),('entries_level3_13_14.json','l3u14_029')]:
            e=next(x for x in rows(f) if x['id']==i)
            self.assertEqual(e['source_provenance']['hadith_attribution_scope'],'al_hakim_matching_excerpt_with_extra_closing_word_and_abu_dawud_variant')
            self.assertEqual(e['example_evidence'][1],'printed_hadith_excerpt_compared_chain_disputed')
            self.assertTrue(e['examples_ar'][1].startswith(n('اتَّقُوا الْمَلَاعِنَ الثَّلَاثَ:')))
        s=next(x for x in rows('entries_nouns_environment_20261025.json') if x['id']=='ind_noun_environment_20261026_142')
        self.assertEqual(s['examples_ar'][0],'اقْتَرَبَ مَوْسِمُ الْإِجَازَاتِ.')
        self.assertIn(n('بَدَأَ مَوْسِمُ الْحَصَادِ فِي الْقَرْيَةِ.'),s['examples_ar'])
