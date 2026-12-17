import json
import unittest
import unicodedata as u
from pathlib import Path
D=Path('assets/data')
def read(p):
    data=json.loads((D/p).read_text())
    return data['entries'] if isinstance(data,dict) and 'entries' in data else data
class Print330RightTop(unittest.TestCase):
    def test_junction_and_furnishings(self):
        a,b=read('entries_bayna_print330_right_top_20261217.json')
        self.assertEqual((a['arabic'],b['arabic']),('مَفْرِقٌ','مَفْرُوشَاتٌ'))
        self.assertEqual(a['example_evidence'],['printed_source_example']*2)
        self.assertEqual(b['example_evidence'],['editorial_example_i3rab_reviewed'])
    def test_mincer_keeps_old_id_and_correct_verb(self):
        x=next(e for e in read('entries_editorial_culinary_20261026.json') if e['id']=='editorial_culinary_20261026_059')
        self.assertEqual(x['arabic'],'مِفْرَمَةٌ')
        self.assertEqual(x['visual_verification']['pdf_page'],333)
        self.assertIn(u.normalize('NFC','تُجَزِّئُ'),x['meaning_ar'])
        self.assertEqual(x['example_evidence'][:2],['printed_source_example','editorial_example_i3rab_reviewed'])
