import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1] / 'assets/data'


class Topic6RemainingIndex(unittest.TestCase):
    def test_examples_are_traced_to_dialogue_or_model_without_new_slots(self):
        cases = {
            'l1u4_015': (23, 158, 'أَعْمَلُ فِي اللَّيْلِ.'),
            'bayna_textbook_v1u1_026': (27, 160, 'لِلصَّلَاةِ فِي الْمَسْجِدِ الْحَرَامِ.'),
            'l1u6_032': (29, 160, 'أَنَا مُسَافِرٌ إِلَى الْمَدِينَةِ.'),
            'l1u6_031': (35, 167, 'لِمَاذَا أَنْتَ مُسَافِرٌ إِلَى مَكَّةَ؟'),
            'level1_topic1_036': (37, 158, 'ضَعِ الْمُنَبِّهَ بِجَانِبِكَ.'),
        }
        cards = {
            e['id']: e
            for source in ('entries.json', 'entries_bayna_textbook_v1u1_20261208.json')
            for e in json.loads((ROOT / source).read_text())['entries']
            if e['id'] in cases
        }
        for key, (position, pdf, phrase) in cases.items():
            with self.subTest(id=key):
                entry = cards[key]
                ref, = (r for r in entry['book_references']
                        if (r['book'], r['chapter'], r.get('printed_glossary_position')) == (1, 6, position))
                self.assertEqual(ref['source_type'], 'print_textbook_index_position')
                self.assertEqual(ref['printed_glossary_page'], 236)
                self.assertEqual(ref.get('verified_lesson_model_pdf_page', ref['pdf_lesson_page']), pdf)
                phrase = normalize('NFC', phrase)
                self.assertEqual(ref['verified_lesson_phrase'], phrase)
                self.assertEqual(entry['examples_ar'].count(phrase), 1)
                self.assertEqual(len(entry['examples_ar']), len(entry['example_evidence']))
                self.assertEqual(entry['example_evidence'][entry['examples_ar'].index(phrase)],
                                 'printed_textbook_lesson_example')
        wasl = cards['level1_topic1_036']
        ref, = (r for r in wasl['book_references'] if r.get('printed_glossary_position') == 37 and r['chapter'] == 6)
        self.assertEqual(ref['verified_grammar_table_imperative'], 'ضَعْ')
        self.assertNotEqual(ref['verified_grammar_table_imperative'], ref['verified_lesson_phrase'].split()[0])
