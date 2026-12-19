import json
from pathlib import Path
import re
import unicodedata as u
import unittest

ROOT=Path(__file__).resolve().parents[1]
IDS={'level1_topic1_050':(41,29,374),'level1_topic1_051':(42,29,375),
 'bayna_textbook_v1u1_043':(43,29,376),'bayna_textbook_v1u1_046':(46,24,None),
 'bayna_textbook_v1u1_047':(47,27,None),'bayna_textbook_v1u1_048':(48,None,None)}
def plain(s):
 return ''.join(c for c in u.normalize('NFD',s) if u.category(c)!='Mn')
class FinalGroupReview(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.cards={}
  for f in ('entries_bayna_textbook_v1u1_20261208.json','entries.json'):
   for x in json.loads((ROOT/'assets/data'/f).read_text())['entries']:
    if x['id'] in IDS:
     assert x['id'] not in cls.cards
     cls.cards[x['id']]=x
 def test_positions_examples_and_arabic(self):
  for i,(k,lesson,scan) in IDS.items():
   with self.subTest(i=i):
    x=self.cards[i]
    refs=[r for r in x['book_references'] if r.get('printed_glossary_position')==k and r.get('chapter')==1]
    self.assertEqual(len(refs),1)
    self.assertEqual(refs[0]['pdf_glossary_page'],257)
    self.assertEqual(refs[0].get('pdf_lesson_page'),lesson)
    self.assertEqual(x.get('source_provenance',{}).get('pdf_page'),scan)
    self.assertEqual(len(x['example_evidence']),len(x['examples_ar']))
    tx=json.dumps({f:x.get(f) for f in ('meaning_ar','usage_note_ar','examples_ar','grammar','synonyms','antonyms','additional_meanings_ar')},ensure_ascii=False)
    self.assertEqual(tx,u.normalize('NFC',tx))
    self.assertIsNone(re.search(r'[А-Яа-яЁё]',tx))
 def test_suffix_roles_and_lesson_uncertainty(self):
  c=self.cards
  self.assertIn('مفعول مطلق',plain(c['bayna_textbook_v1u1_046']['usage_note_ar']))
  self.assertIn('تاء التانيث',plain(' '.join(c['bayna_textbook_v1u1_047']['grammar'])))
  self.assertIn('تدرسين',plain(' '.join(c['bayna_textbook_v1u1_048']['grammar'])))
  self.assertEqual(c['bayna_textbook_v1u1_048']['book_references'][0]['context_status'],'printed_grammar_label_only')
  self.assertNotIn('synonym',c['bayna_textbook_v1u1_043'])
  self.assertEqual(c['bayna_textbook_v1u1_043']['synonyms'],[])
  self.assertEqual(c['bayna_textbook_v1u1_043']['example_evidence'].count('printed_source_example'),5)
