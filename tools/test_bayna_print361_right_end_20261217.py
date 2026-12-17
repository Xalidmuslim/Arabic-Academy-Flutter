import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def n(s): return u.normalize('NFC',s)
def rows(f): return json.loads((D/f).read_text())['entries']
def one(f,k): return next(x for x in rows(f) if x['id']==k)
class Print361RightEnd(unittest.TestCase):
 def test_new_heads_and_correct_citation(self):
    a,b=rows('entries_bayna_print361_right_end_20261217.json')
    self.assertEqual([x['arabic'] for x in (a,b)], list(map(n,['نَقَضَ','نُقْطَةٌ'])))
    self.assertEqual(a['example_evidence'][3],'printed_quran_excerpt')
    self.assertEqual(a['source_provenance']['quran_reference'],'16:92')
    self.assertTrue(a['examples_ar'][3].endswith(n('مِنْ بَعْدِ قُوَّةٍ')))
    self.assertIn(n('عِشْرِينَ كِيلًا'),b['examples_ar'][1])
 def test_existing_forms_and_cross_column(self):
    a=one('entries_verbs_home_20261025.json','editorial_verbs_home_20261025_065')
    self.assertTrue(a['source_provenance']['continued_in_left_column'])
    self.assertTrue(a['examples_ar'][2].endswith(n('حَضَرُوا الِاجْتِمَاعَ.')))
    self.assertIn(n('مِنَ الْعَرَبِيَّةِ إِلَى الْإِنْجِلِيزِيَّةِ'),a['examples_ar'][4])
    for f,k in [('entries.json','l2u04_026'),('entries_nouns_transport_20261025.json','ind_noun_transport_20261026_001')]:
        b=one(f,k)
        self.assertEqual(b['source_provenance']['cross_reference'],n('نَقَلَ'))
        self.assertNotIn('printed_source_example',b['example_evidence'])
