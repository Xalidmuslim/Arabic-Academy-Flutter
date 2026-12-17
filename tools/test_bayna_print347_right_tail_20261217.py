import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print347RightTail(unittest.TestCase):
    def test_feature_written_with_fatha_sukun(self):
        x,=rows('entries_bayna_print347_right_tail_20261217.json')
        self.assertEqual(x['arabic'],n('مَيْزَةٌ'))
        self.assertEqual(x['examples_ar'],[n('أَهَمُّ مَيْزَاتِهِ الْكَرَمُ وَالشَّجَاعَةُ.')])
    def test_stable_scale_identity_and_exact_excerpt(self):
        for f,i in [('entries_daily_food_20261025.json','editorial_daily_food_20261025_030'),('entries_level3_09_10.json','l3u09_014'),('entries_semantic_disambiguation_20261025.json','semantic_polysemy_20261025_057')]:
            x=next(x for x in rows(f) if x['id']==i)
            self.assertEqual(x['source_provenance']['quran_reference'],'6:152')
            self.assertEqual(x['examples_ar'][1],n('وَأَوْفُوا الْكَيْلَ وَالْمِيزَانَ بِالْقِسْطِ'))
    def test_distinct_hadith_record_not_duplicated(self):
        x=next(x for x in rows('entries_bayna_textbook_v4u06_20261211.json') if x['id']=='bayna_textbook_v4u06_037')
        self.assertEqual(x['examples_ar'][1],n('اعْمَلُوا فَكُلٌّ مُيَسَّرٌ لِمَا خُلِقَ لَهُ'))
        self.assertEqual(x['example_evidence'][1],'printed_hadith_excerpt')
        self.assertEqual(len([s for s in x['examples_ar'] if 'اعْمَلُوا' in s]),1)
