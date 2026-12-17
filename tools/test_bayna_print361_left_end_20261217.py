import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def n(s): return u.normalize('NFC',s)
def rows(f): return json.loads((D/f).read_text())['entries']
def one(f,k): return next(x for x in rows(f) if x['id']==k)
class Print361LeftEnd(unittest.TestCase):
 def test_new_heads_and_verse_continuation(self):
    a,b,c,d=rows('entries_bayna_print361_left_end_20261217.json')
    self.assertEqual([x['arabic'] for x in (a,b,c,d)],list(map(n,['نُكَافٌ','نَكْبَةٌ','نُكْتَةٌ','نَكَحَ'])))
    self.assertEqual(a['example_evidence'][0],'printed_source_example_linguistic_not_medical_guidance')
    self.assertIn(n('نِكَاتًا'),c['examples_ar'][1])
    self.assertEqual(d['source_provenance']['example_continuation_printed_page'],362)
    self.assertTrue(d['examples_ar'][1].endswith(n('وَسَاءَ سَبِيلًا')))
    self.assertEqual(d['example_evidence'],['printed_quran_excerpt','printed_quran_full_verse'])
 def test_existing_noun_keeps_distinct_sources(self):
    a=one('entries_bayna_textbook_v4u03_20261211.json','bayna_textbook_v4u03_064')
    self.assertTrue(a['book_references'])
    self.assertEqual(a['source_provenance']['quran_reference'],'4:6')
    self.assertEqual(a['example_evidence'][1:3],['printed_quran_excerpt','printed_hadith_excerpt'])
    self.assertIn(n('بِوَلِيٍّ'),a['examples_ar'][2])
