import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def n(s): return u.normalize('NFC',s)
def rows(f): return json.loads((D/f).read_text())['entries']
def one(f,k): return next(x for x in rows(f) if x['id']==k)
class Print362RightEnd(unittest.TestCase):
 def test_new_heads_and_exact_verse_boundaries(self):
    a,b=rows('entries_bayna_print362_right_end_20261217.json')
    self.assertEqual([x['arabic'] for x in (a,b)],list(map(n,['نَكَصَ','نَكَّلَ'])))
    self.assertIn(n('يَنْكِصُ'),a['grammar'][0])
    self.assertTrue(a['examples_ar'][1].endswith(n('عَلَى عَقِبَيْهِ')))
    self.assertEqual(b['example_evidence'][1],'printed_quran_excerpt_masdar')
    self.assertEqual(b['source_provenance']['quran_reference'],'4:84')
 def test_old_ids_and_checked_plural(self):
    for f,k in [('entries_daily_food_20261025.json','editorial_daily_food_20261025_049'),('entries_editorial_culinary_20261026.json','editorial_culinary_20261026_174')]:
        a=one(f,k)
        self.assertIn(n('نَكَهَاتٌ'),a['grammar'][0])
        self.assertIn(n('نَكْهَاتٌ'),a['grammar'][0])
    for f,k in [('entries_verbs_nature_20261025.json','editorial_verbs_nature_20261025_060'),('entries_level2_11_12.json','l2u12_028')]:
        a=one(f,k)
        self.assertEqual(a['source_provenance']['printed_page'],362)
        self.assertIn(n('يَنْمُو'),a['grammar'][0])
