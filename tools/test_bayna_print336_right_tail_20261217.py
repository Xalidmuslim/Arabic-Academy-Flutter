import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']

class Print336RightTail(unittest.TestCase):
    def test_scoped_new_heads_and_distinct_senses(self):
        a,b,c = read('entries_bayna_print336_right_tail_20261217.json')
        self.assertEqual((a['arabic'],b['arabic'],c['arabic']),('مُلْحِدٌ','مَلْحَمَةٌ','مَلْحُوظَةٌ'))
        self.assertIn(norm('انْتِسَابِهِ السِّيَاسِيِّ'),a['usage_note_ar'])
        self.assertIn('بِدِينٍ',a['source_provenance']['printed_gloss_editorial_distinction_ar'])
        self.assertEqual(b['example_evidence'],['editorial_example_i3rab_reviewed'])
        self.assertEqual(len(b['additional_meanings_ar']),2)
        self.assertEqual(c['examples_ar'][0],'كَتَبَ الْقَارِئُ مَلْحُوظَاتِهِ عَلَى الْكِتَابِ فِي خَمْسَةِ أَسْطُرٍ.')

    def test_summary_aliases_and_original_examples(self):
        for f,key in [('entries_nouns_education_20261025.json','ind_noun_education_20261025_019'),('entries.json','l2u05_025'),('entries_daily_education_20261025.json','editorial_daily_education_20261025_018')]:
            e = next(e for e in read(f) if e['id']==key)
            self.assertEqual(e['source_provenance']['printed_page'],336)
            self.assertEqual(e['example_evidence'][:2],['printed_source_example']*2)
            self.assertIn(norm('مُلَخِّصٌ'),e['usage_note_ar'])
