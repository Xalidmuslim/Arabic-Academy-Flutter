import json
import unittest
from pathlib import Path
D=Path('assets/data')
def read(p):
    data=json.loads((D/p).read_text())
    return data['entries'] if isinstance(data,dict) and 'entries' in data else data
class Print332RightTop(unittest.TestCase):
    def test_destination_and_aim_preserve_printed_vowels(self):
        a,b,c=read('entries_bayna_print332_right_top_20261217.json')
        self.assertEqual((a['arabic'],b['arabic'],c['arabic']),('مَقْصَدٌ','مَقْصِدٌ','مَقْصَفٌ'))
        self.assertIn('مَقْصَدُنَا',a['examples_ar'][0])
        self.assertIn('مَقْصِدَ',b['examples_ar'][0])
        self.assertIn('مَقَاصِفُ',c['grammar'][0])
    def test_intended_keeps_older_id_and_an_example(self):
        x=next(x for x in read('entries_adjectives_context_20261025.json') if x['id']=='ind_adjective_context_20261025_141')
        self.assertEqual(x['arabic'],'مَقْصُودٌ')
        self.assertEqual(x['example_evidence'],['printed_source_example','editorial_example_i3rab_reviewed'])
