import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print351LeftMiddle(unittest.TestCase):
    def test_spring_vs_verb_and_book_reference(self):
        a,=rows('entries_bayna_print351_left_middle_20261217.json')
        self.assertEqual(a['arabic'],n('نَبَعَ'))
        b=next(x for x in rows('entries_level3_13_14.json') if x['id']=='l3u14_004')
        self.assertEqual(b['source_provenance']['quran_reference'],'39:21')
        self.assertIn(n('جَمْعُ «يَنْبُوعٍ»'),b['grammar'][0])
        self.assertEqual(b['example_evidence'][1],'printed_quran_excerpt')
    def test_waking_and_attention_same_stable_ids(self):
        for f,k in [('entries.json','l1u6_013'),('entries_verbs_learning_20261025.json','editorial_verbs_learning_20261025_035')]:
            a=next(x for x in rows(f) if x['id']==k)
            self.assertIn(n('بُكَاءُ الطِّفْلِ الْأُمَّ'),a['examples_ar'][0])
            self.assertIn(n('إِلَى أَخْطَائِهِمْ'),a['examples_ar'][1])
