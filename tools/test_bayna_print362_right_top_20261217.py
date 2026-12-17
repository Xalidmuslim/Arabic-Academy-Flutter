import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def n(s): return u.normalize('NFC',s)
class Print362RightTop(unittest.TestCase):
 def setUp(self):
    self.rows=json.loads((D/'entries_bayna_print362_right_top_20261217.json').read_text())['entries']
 def test_distinct_verse_vocalization(self):
    a,b,c,d=self.rows
    self.assertEqual([x['arabic'] for x in (a,b,c,d)],list(map(n,['نَكَدٌ','نُكْرَانٌ','نَكَّسَ','نَكْسَةٌ'])))
    self.assertEqual(a['source_provenance']['quran_reference'],'7:58')
    self.assertTrue(a['examples_ar'][1].endswith(n('نَكِدًا')))
    self.assertIn(n('إِقْرَارٌ'), ' '.join(b['antonyms']))
 def test_flag_and_relapse_stay_distinct(self):
    c,d=self.rows[2:]
    self.assertIn(n('تُنَكِّسُ'),c['examples_ar'][1])
    self.assertIn(n('رَفَعَ'),' '.join(c['antonyms']))
    self.assertEqual(d['example_evidence'][1],'printed_source_example_linguistic_not_medical_guidance')
