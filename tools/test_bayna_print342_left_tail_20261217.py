import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print342LeftTail(unittest.TestCase):
    def test_four_cross_references(self):
        r=rows('entries_bayna_print342_left_tail_20261217.json')
        self.assertEqual([x['arabic'] for x in r],[n(x) for x in ('مَهَاذِيرُ','مَهَارِيسُ','مَهَازِلُ','مَهَالِكُ')])
        self.assertEqual([x['source_provenance']['cross_reference'] for x in r],[n(x) for x in ('مِهْذَارٌ','مِهْرَاسٌ','مَهْزَلَةٌ','مَهْلَكَةٌ')])
        self.assertTrue(all(x['example_evidence']==['editorial_example_i3rab_reviewed'] for x in r))
    def test_skill_four_previous_ids_and_correct_vowel(self):
        for f,i in [('entries_level3_05_06.json','l3u05_018'),('entries_nouns_education_20261025.json','ind_noun_education_20261025_115'),('entries.json','l2u05_010'),('entries_daily_education_20261025.json','editorial_daily_education_20261025_062')]:
            e=next(x for x in rows(f) if x['id']==i)
            self.assertEqual(e['source_provenance']['print_column'],'left')
            self.assertEqual(e['source_provenance']['printed_page'],342)
            self.assertIn('أَرْبَعٌ',e['examples_ar'][1])
            if i.endswith('_062'):
                self.assertIn(n('تَحَسَّنَتْ مَهَارَتُهُ فِي الْكِتَابَةِ.'),e['examples_ar'])
                self.assertNotIn(n('تَحَسَّنَتْ مِهَارَتُهُ فِي الْكِتَابَةِ.'),e['examples_ar'])
