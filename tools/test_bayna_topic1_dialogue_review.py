import json
from pathlib import Path
import re
import unicodedata as u
import unittest

ROOT=Path(__file__).resolve().parents[1]
IDS={'demo6':(32,29,313),'l1u4_032':(34,26,342),'bayna_textbook_v1u1_035':(35,26,None),
     'level1_topic1_016':(36,29,347),'bayna_textbook_v1u1_037':(37,26,361),
     'level1_topic1_048':(38,29,371),'level1_topic1_049':(39,29,371),'l1u4_028':(40,26,373)}
def plain(s):
    return ''.join(c for c in u.normalize('NFD',s) if u.category(c)!='Mn')

class DialogueReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cards={}
        for f in ('entries_bayna_textbook_v1u1_20261208.json','entries.json'):
            for x in json.loads((ROOT/'assets/data'/f).read_text())['entries']:
                if x['id'] in IDS:
                    assert x['id'] not in cls.cards
                    cls.cards[x['id']]=x
    def test_book_positions_and_examples(self):
        for i,(k,lesson,scan) in IDS.items():
            with self.subTest(i=i):
                x=self.cards[i]
                refs=[r for r in x['book_references'] if r.get('printed_glossary_position')==k and r.get('chapter')==1]
                self.assertEqual(len(refs),1)
                self.assertEqual(refs[0]['pdf_glossary_page'],257)
                self.assertEqual(refs[0]['pdf_lesson_page'],lesson)
                self.assertEqual(x.get('source_provenance',{}).get('pdf_page'),scan)
                self.assertEqual(len(x['example_evidence']),len(x['examples_ar']))
                tx=json.dumps({f:x.get(f) for f in ('meaning_ar','usage_note_ar','examples_ar','grammar','synonyms','antonyms','additional_meanings_ar')},ensure_ascii=False)
                self.assertEqual(tx,u.normalize('NFC',tx))
                self.assertIsNone(re.search(r'[А-Яа-яЁё]',tx))
    def test_occupations_and_answers(self):
        c=self.cards
        self.assertNotIn('المسالة',plain(c['demo6']['usage_note_ar']))
        self.assertIn('مدرسان',plain(' '.join(c['demo6']['grammar'])))
        self.assertIn('مهندسان',plain(' '.join(c['level1_topic1_016']['grammar'])))
        self.assertIn('التبعيض',plain(' '.join(c['l1u4_032']['additional_meanings_ar'])))
        self.assertIn('بلى',plain(c['bayna_textbook_v1u1_037']['usage_note_ar']))
        self.assertIn('المبهم',plain(c['l1u4_028']['usage_note_ar']))
        self.assertFalse(c['bayna_textbook_v1u1_035']['antonyms'])
        self.assertEqual(c['level1_topic1_048']['example_evidence'].count('printed_quran_full_verse'),1)
        self.assertEqual(c['level1_topic1_049']['example_evidence'].count('printed_quran_excerpt'),1)
