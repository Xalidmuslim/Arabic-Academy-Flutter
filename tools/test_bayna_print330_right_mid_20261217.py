import json
import unittest
from pathlib import Path
D = Path('assets/data')
def read(p):
    data=json.loads((D/p).read_text())
    return data['entries'] if isinstance(data,dict) and 'entries' in data else data
def find(p,k):
    return next(x for x in read(p) if x['id']==k)
class Print330RightMid(unittest.TestCase):
    def test_hinge_and_anatomical_joint_keep_separate_stable_ids(self):
        a=find('entries_practical_crafts_20261025.json','editorial_crafts_20261025_023')
        b=find('entries_nouns_health_20261025.json','ind_noun_health_20261025_062')
        self.assertEqual((a['arabic'],b['arabic']),('مِفْصَلٌ','مَفْصِلٌ'))
        self.assertEqual(b['source_provenance']['printed_headword'],'مِفْصَلٌ')
        self.assertEqual(len(a['examples_ar']),3)
        self.assertIn('مِفْصَلِ يَدِي',b['examples_ar'][0])
        self.assertIn('مَفْصِلَ',b['examples_ar'][1])
    def test_thinker_documented_with_original_examples(self):
        a,=read('entries_bayna_print330_right_mid_20261217.json')
        self.assertEqual(a['visual_verification']['printed_page'],330)
        self.assertEqual(a['example_evidence'],['printed_source_example']*2)
