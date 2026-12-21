import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1] / 'assets/data'


class Topic6DialogueExamples(unittest.TestCase):
    def test_exact_lesson_examples_are_not_dictionary_quotes(self):
        cases = {
            'bayna_textbook_v1u6_012': (12, 162, 'أَنَا ذَاهِبٌ إِلَى الْمَسْجِدِ.'),
            'l1u6_006': (18, 160, 'أَرْكَبُ الطَّائِرَةَ.'),
            'demo20': (25, 162, 'الْمَسْجِدُ قَرِيبٌ.'),
            'l1u6_001': (28, 158, 'أَعْمَلُ فِي اللَّيْلِ.'),
            'l1u6_007': (30, 162, 'هَلْ أَنْتَ مَرِيضٌ؟'),
            'bayna_textbook_v1u6_033': (33, 162, 'أَنَا ذَاهِبٌ مَعَكَ.'),
        }
        cards = {
            e['id']: e
            for source in ('entries.json', 'entries_bayna_textbook_v1u6_20261209.json')
            for e in json.loads((ROOT / source).read_text())['entries']
            if e['id'] in cases
        }
        self.assertEqual(len(cards), len(cases))
        for key, (position, pdf, phrase) in cases.items():
            with self.subTest(id=key):
                entry = cards[key]
                ref, = (r for r in entry['book_references']
                        if (r['book'], r['chapter'], r.get('printed_glossary_position')) == (1, 6, position))
                self.assertEqual(ref['printed_lesson_page'], pdf - 22)
                self.assertEqual(ref['pdf_lesson_page'], pdf)
                self.assertEqual(ref['source_type'], 'print_textbook_index_position')
                self.assertEqual(ref['verified_textbook_witness_type'], 'verified_lesson_dialogue')
                phrase = normalize('NFC', phrase)
                self.assertEqual(ref['verified_lesson_phrase'], phrase)
                self.assertEqual(entry['examples_ar'].count(phrase), 1)
                self.assertEqual(len(entry['examples_ar']), len(entry['example_evidence']))
                self.assertEqual(entry['example_evidence'][entry['examples_ar'].index(phrase)],
                                 'printed_textbook_lesson_example')
