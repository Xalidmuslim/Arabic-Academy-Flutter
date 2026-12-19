import json
from pathlib import Path
import re
import unicodedata as ud
import unittest

ROOT=Path(__file__).resolve().parents[1]
IDS={'bayna_textbook_v1u1_022':22,'bayna_textbook_v1u1_023':23,'level1_topic1_054':24,
     'bayna_textbook_v1u1_025':25,'bayna_textbook_v1u1_026':26,'l1u4_030':27}
FILES=('entries_bayna_textbook_v1u1_20261208.json','entries.json')
def plain(s):
    return ''.join(c for c in ud.normalize('NFD',s) if ud.category(c)!='Mn')

class AddressReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cards={}
        for f in FILES:
            for x in json.loads((ROOT/'assets/data'/f).read_text())['entries']:
                if x['id'] in IDS:
                    assert x['id'] not in cls.cards
                    cls.cards[x['id']]=x
    def test_book_positions_and_examples(self):
        for i,k in IDS.items():
            with self.subTest(i=i):
                x=self.cards[i]
                refs=[r for r in x['book_references'] if r.get('printed_glossary_position')==k and r.get('chapter')==1]
                self.assertEqual(len(refs),1)
                self.assertEqual(refs[0]['pdf_glossary_page'],257)
                self.assertEqual(refs[0]['pdf_lesson_page'],24 if k==26 else 25)
                self.assertEqual(len(x['example_evidence']),len(x['examples_ar']))
                tx=json.dumps({f:x.get(f) for f in ('meaning_ar','usage_note_ar','examples_ar','grammar','synonyms','antonyms','additional_meanings_ar')},ensure_ascii=False)
                self.assertEqual(tx,ud.normalize('NFC',tx))
                self.assertIsNone(re.search(r'[А-Яа-яЁё]',tx))
    def test_address_not_deictic_and_lam_senses(self):
        for i in ('022','023'):
            x=self.cards['bayna_textbook_v1u1_'+i]
            self.assertIn('ذلك',plain(x['usage_note_ar']))
            self.assertIn('محل نصب',plain(' '.join(x['grammar'])))
            self.assertEqual(x['synonyms'],[])
            self.assertEqual(x['antonyms'],[])
        x=self.cards['bayna_textbook_v1u1_026']
        self.assertIn('التعليل',plain(' '.join(x['additional_meanings_ar'])))
        self.assertIn('مريم',plain(x['usage_note_ar']))
    def test_question_first_and_printed_evidence(self):
        x=self.cards['l1u4_030']
        self.assertIn('اسم استفهام',plain(x['meaning_ar']))
        self.assertIn('لا تنسب',plain(x['usage_note_ar']))
        self.assertEqual(x['source_provenance']['printed_page'],298)
        self.assertEqual(x['example_evidence'].count('printed_quran_full_verse'),1)
