import json
import re
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets/data'
SPECS = {'demo7': (13, 99), 'demo_new0': (11, 100), 'demo4': (11, 101),
         'bayna_textbook_v1u1_lesson_102': (11, 102)}

class TopicOneProfessions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        files = ['entries.json', 'entries_bayna_textbook_v1u1_20261208.json']
        cls.cards = {x['id']: x for f in files
                     for x in json.loads((DATA / f).read_text())['entries']}

    def test_exact_lesson_links_are_not_glossary_positions(self):
        for key, (printed, order) in SPECS.items():
            with self.subTest(key=key):
                self.assertIn(key, self.cards)
                card = self.cards[key]
                refs = [r for r in card['book_references']
                        if r.get('source_type') == 'print_textbook_lesson_word'
                        and r.get('book') == 1 and r.get('chapter') == 1]
                self.assertEqual(len(refs), 1)
                ref = refs[0]
                self.assertEqual((ref['part'], ref['printed_lesson_page'],
                                  ref['pdf_lesson_page'], ref['index']),
                                 (1, printed, printed + 22, order))
                self.assertNotIn('printed_glossary_position', ref)
                self.assertTrue(ref['source_url'].endswith(f'.pdf#page={printed + 22}'))
                self.assertEqual(len(card['example_evidence']), len(card['examples_ar']))
                fields = ('meaning_ar', 'grammar', 'examples_ar', 'usage_note_ar', 'synonyms', 'antonyms')
                content = json.dumps({k: card[k] for k in fields}, ensure_ascii=False)
                self.assertEqual(content, unicodedata.normalize('NFC', content))
                self.assertIsNone(re.search(r'[А-Яа-яЁё]', content))

    def test_examples_number_and_feminine_titles(self):
        c = self.cards
        self.assertIn('printed_textbook_lesson_example', c['demo7']['example_evidence'])
        self.assertIn('printed_source_example', c['demo_new0']['example_evidence'])
        self.assertIn('أَطِبَّةٌ', ' '.join(c['demo_new0']['grammar']))
        self.assertEqual(c['demo4']['arabic'], 'مُدَرِّسَةٌ')
        self.assertEqual(c['bayna_textbook_v1u1_lesson_102']['arabic'], 'مُهَنْدِسَةٌ')
        self.assertEqual(c['l1u4_002']['arabic'], 'مَدْرَسَةٌ')
        self.assertEqual(c['level1_topic1_016']['arabic'], 'مُهَنْدِسٌ')
