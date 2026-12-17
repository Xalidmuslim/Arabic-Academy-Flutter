import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print351Join(unittest.TestCase):
    def test_cross_column_example_and_pulse(self):
        a,b=rows('entries_bayna_print351_column_join_20261217.json')
        self.assertEqual(a['source_provenance']['continues_in_column'],'left')
        self.assertIn(n('وَأَخْرَجَ الْكَنْزَ'),a['examples_ar'][0])
        self.assertEqual(b['arabic'],n('نَبَضَ'))
        c=next(x for x in rows('entries_nouns_health_20261025.json') if x['id']=='ind_noun_health_20261025_051')
        self.assertEqual(c['arabic'],n('نَبْضٌ'))
        self.assertIn(n('نَبْضًا خَفِيفًا'),c['examples_ar'][1])
