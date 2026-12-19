import json
from pathlib import Path
import unittest
import unicodedata

SPECS = {'bayna_textbook_v1u1_021': (31, 59), 'level1_topic1_016': (38, 60),
         'demo6': (38, 61), 'demo_new0': (38, 62),
         'bayna_textbook_v1u1_lesson_102': (39, 63),
         'demo4': (39, 64), 'bayna_textbook_v1u1_020': (39, 65),
         'demo1': (37, 66), 'demo11': (38, 67), 'l1u2_006': (38, 68),
         'level1_topic1_048': (39, 69), 'level1_topic1_049': (39, 70),
         'demo15': (46, 71), 'demo16': (46, 72),
         'level1_topic1_052': (39, 73), 'bayna_print32_20261206_013': (39, 74),
         'level1_topic1_050': (39, 75), 'level1_topic1_051': (39, 76)}

class TopicTwoLessonWords(unittest.TestCase):
    def test_exact_lesson_refs(self):
        names = ('entries.json','entries_bayna_textbook_v1u1_20261208.json','entries_bayna_print32_20261206.json')
        cards = {e['id']:e for name in names
                 for e in json.loads((Path('assets/data')/name).read_text())['entries']}
        for key,(page,index) in SPECS.items():
            with self.subTest(key=key):
                e = cards[key]
                refs = [r for r in e['book_references'] if r.get('book') == 1
                        and r.get('chapter') == 2 and r.get('source_type') == 'print_textbook_lesson_word']
                self.assertEqual(len(refs),1)
                r = refs[0]
                self.assertEqual((r['part'],r['printed_lesson_page'],r['pdf_lesson_page'],r['index']),
                                 (1,page,page+22,index))
                self.assertTrue(r['source_url'].endswith(f'.pdf#page={page+22}'))
                self.assertNotIn('printed_glossary_position',r)
                self.assertNotIn(' ',e['arabic'])
                if key not in ('demo11','demo15'):
                    self.assertEqual(e['antonyms'],[])
                self.assertEqual(e['arabic'],unicodedata.normalize('NFC',e['arabic']))
