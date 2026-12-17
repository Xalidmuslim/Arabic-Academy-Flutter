import json
import unittest
import unicodedata as u
from pathlib import Path
D=Path('assets/data')
def read(p):
    data=json.loads((D/p).read_text())
    return data['entries'] if isinstance(data,dict) and 'entries' in data else data
def find(p,k):
    return next(x for x in read(p) if x['id']==k)
class Print332LeftTop(unittest.TestCase):
    def test_exact_printed_heads_and_register_sense(self):
        a,b,c=read('entries_bayna_print332_left_top_20261217.json')
        self.assertEqual([x['arabic'] for x in [a,b,c]],[u.normalize('NFC',x) for x in ['مَقْهًى','مُقَوِّمٌ','مُقَيَّدٌ']])
        self.assertEqual(c['example_evidence'],['printed_source_example']*2)
        self.assertIn(u.normalize('NFC','مُسَجَّلٌ'),c['synonyms'][1])
    def test_measurement_old_ids_keep_original_examples(self):
        for p,k in [('entries.json','l2u01_019'),('entries_nouns_education_20261025.json','ind_noun_education_20261025_053')]:
            x=find(p,k)
            self.assertEqual(x['arabic'],'مِقْيَاسٌ')
            self.assertEqual(x['example_evidence'][:2],['printed_source_example']*2)
            self.assertEqual(x['source_provenance']['print_column'],'left')
