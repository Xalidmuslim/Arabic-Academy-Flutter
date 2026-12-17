import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print354RightMiddle(unittest.TestCase):
    def test_denunciation_and_regret(self):
        a,=rows('entries_bayna_print354_right_mid_20261217.json')
        self.assertEqual(a['arabic'],n('نَدَّدَ'))
        self.assertIn(n('بِمَا يَقُومُ بِهِ'),a['examples_ar'][0])
        b=next(x for x in rows('entries_bayna_textbook_v3u11_20261210.json') if x['id']=='bayna_textbook_v3u11_053')
        self.assertIn(n('فَوَاتِ الْأَوَانِ'),b['examples_ar'][1])
    def test_seminar_stable_aliases_retained(self):
        for f,k in [('entries_nouns_education_20261025.json','ind_noun_education_20261025_012'),('entries_daily_education_20261025.json','editorial_daily_education_20261025_005')]:
            e=next(x for x in rows(f) if x['id']==k)
            self.assertIn(n('تُعْقَدُ فِي الْجَامِعَةِ'),e['examples_ar'][0])
            self.assertEqual(e['source_provenance']['print_segment'],'middle')
