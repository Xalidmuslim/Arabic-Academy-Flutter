import json
import unittest
from pathlib import Path
D = Path('assets/data')
F = 'entries_bayna_print328_left_tail_20261217.json'
def read(p):
    data=json.loads((D/p).read_text())
    return data['entries'] if isinstance(data,dict) and 'entries' in data else data
def find(p,k):
    return next(x for x in read(p) if x['id']==k)
class Print328LeftTail(unittest.TestCase):
    def test_exact_printed_plurals_and_backbiting(self):
        rows=read(F)
        self.assertEqual([x['arabic'] for x in rows],['مَغَانِمُ','مُغْتَابٌ'])
        self.assertEqual(rows[0]['source_provenance']['cross_reference'],'مَغْنَمٌ')
        self.assertEqual(rows[1]['example_evidence'],['printed_source_example'])
        self.assertIn('sunnah.com/muslim:2589', ' '.join(rows[1]['sources']))
    def test_west_and_sunset_have_separate_senses(self):
        x=find('entries.json','l1u6_024')
        self.assertEqual(x['source_provenance']['quran_reference'],'18:86')
        self.assertTrue(x['examples_ar'][2].endswith('فِي عَيْنٍ حَمِئَةٍ'))
        self.assertIn('مَشْرِقٌ',x['antonyms'][0])
    def test_both_ladle_ids_stay(self):
        for p,k in [('entries_editorial_culinary_20261026.json','editorial_culinary_20261026_067'),('entries_practical_home_20261025.json','editorial_home_20261025_021')]:
            x=find(p,k)
            self.assertEqual(x['arabic'],'مِغْرَفَةٌ')
            self.assertEqual(x['visual_verification']['printed_page'],328)
            self.assertTrue(x['examples_ar'][0].startswith('خُذِ الْمِغْرَفَةَ'))
