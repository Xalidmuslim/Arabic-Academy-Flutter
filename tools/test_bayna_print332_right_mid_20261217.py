import json
import unittest
from pathlib import Path
D=Path('assets/data')
def read(p):
    data=json.loads((D/p).read_text())
    return data['entries'] if isinstance(data,dict) and 'entries' in data else data
def find(p,k):
    return next(x for x in read(p) if x['id']==k)
class Print332RightMid(unittest.TestCase):
    def test_seat_and_person_and_exact_verse_fragment(self):
        a,b=read('entries_bayna_print332_right_mid_20261217.json')
        self.assertEqual((a['arabic'],b['arabic']),('مَقْطُوعٌ','مُقْعَدٌ'))
        x=find('entries_daily_travel_20261025.json','editorial_daily_travel_20261025_023')
        self.assertEqual(x['arabic'],'مَقْعَدٌ')
        self.assertEqual(x['examples_ar'][1],'فِي مَقْعَدِ صِدْقٍ')
        self.assertEqual(x['example_evidence'][1],'printed_quran_excerpt')
    def test_pan_variations_stay_without_confusing_articles(self):
        for p,k in [('entries_editorial_culinary_20261026.json','editorial_culinary_20261026_050'),('entries_practical_home_20261025.json','editorial_home_20261025_020')]:
            x=find(p,k)
            self.assertEqual(x['arabic'],'مِقْلَاةٌ')
            self.assertIn('مَقَالٍ',x['grammar'][0])
            self.assertIn('الْمَقَالِي',x['grammar'][0])
            self.assertEqual(x['example_evidence'][0],'printed_source_example')
    def test_persuasion_and_defeat(self):
        a,b=read('entries_bayna_print332_right_tail_20261217.json')
        self.assertEqual((a['arabic'],b['arabic']),('مُقْنِعٌ','مَقْهُورٌ'))
        self.assertEqual(a['example_evidence'],['printed_source_example'])
        self.assertIn('غَالِبٌ',b['antonyms'][0])
