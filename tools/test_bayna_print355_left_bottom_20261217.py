import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print355LeftBottom(unittest.TestCase):
    def test_population_example_is_dated_and_forgetting_noun_cross_references(self):
        a,b=rows('entries_bayna_print355_left_bottom_20261217.json')
        self.assertIn(n('سِتَّةِ مِلْيَارَاتِ نَسَمَةٍ'),a['examples_ar'][0])
        self.assertIn(n('تَارِيخِيٌّ'),a['usage_note_ar'])
        self.assertEqual(b['source_provenance']['cross_reference'],n('نَسِيَ'))
        self.assertEqual(b['arabic'],n('نِسْيَانٌ'))
    def test_forget_keeps_both_ids_and_does_not_extend_quran_excerpt(self):
        for f,k in [('entries.json','l2u05_040'),('entries_verbs_learning_20261025.json','editorial_verbs_learning_20261025_009')]:
            e=next(x for x in rows(f) if x['id']==k)
            self.assertEqual(e['source_provenance']['quran_reference'],'2:286')
            self.assertEqual(e['examples_ar'][1],n('رَبَّنَا لَا تُؤَاخِذْنَا إِنْ نَسِينَا أَوْ أَخْطَأْنَا'))
            self.assertEqual(e['example_evidence'][1],'printed_quran_excerpt')
