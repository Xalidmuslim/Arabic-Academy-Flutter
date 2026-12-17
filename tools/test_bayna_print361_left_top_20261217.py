import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def n(s): return u.normalize('NFC',s)
def rows(f): return json.loads((D/f).read_text())['entries']
def one(f,k): return next(x for x in rows(f) if x['id']==k)
class Print361LeftTop(unittest.TestCase):
 def test_new_heads_and_signed_vowel(self):
    a,b,c,d,e=rows('entries_bayna_print361_left_top_20261217.json')
    self.assertEqual([x['arabic'] for x in (a,b,c,d,e)],list(map(n,['نِقْمَةٌ','نَقِيبٌ','نَقِيضٌ','نَقِيقٌ','نِكَاتٌ'])))
    self.assertIn(n('نِقَمٌ'),a['grammar'][0])
    self.assertEqual(b['example_evidence'][:2],['printed_source_example_sira_paraphrase','printed_quran_excerpt'])
    self.assertEqual(b['source_provenance']['quran_reference'],'5:12')
    self.assertIn(n('نُكَتٍ'),e['grammar'][0])
    self.assertEqual(e['source_provenance']['cross_reference'],n('نُكْتَةٌ'))
 def test_existing_adjective(self):
    for f,k in [('entries_adjectives_context_20261025.json','ind_adjective_context_20261025_130'),('entries.json','l1u11_013')]:
        a=one(f,k)
        self.assertIn(n('أَنْقِيَاءُ'),a['grammar'][0])
        self.assertEqual(a['source_provenance']['printed_page'],361)
        self.assertEqual(a['example_evidence'][0],'printed_source_example')
