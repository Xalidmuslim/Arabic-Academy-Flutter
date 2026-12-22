import json
import re
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1] / 'assets/data/entries.json'
N = lambda s: normalize('NFC', s)


class Topic4TimeAndTransport(unittest.TestCase):
    def test_positions_16_to_18_have_typed_lesson_examples_and_verified_index(self):
        entries = {e['id']: e for e in json.loads(ROOT.read_text())['entries']}
        for position, wid, lesson, sentence in (
            (16, 'l1u8_004', 104, 'أَذْهَبُ السَّاعَةَ السَّابِعَةَ.'),
            (17, 'l1u4_003', 104, 'هَلْ تَذْهَبُ بِالسَّيَّارَةِ؟'),
            (18, 'l1u3_033', 108, 'أُشَاهِدُ التِّلْفَازَ.'),
        ):
            with self.subTest(id=wid):
                e = entries[wid]
                ref, = (r for r in e['book_references']
                        if (r['book'], r.get('part'), r['chapter']) == (1, 1, 4))
                self.assertEqual((ref['printed_glossary_position'], ref['pdf_glossary_page'],
                                  ref['pdf_lesson_page'], ref['pdf_alphabetical_index_page']),
                                 (position, 257, lesson, 264))
                original = e['examples_ar'].index(N(sentence))
                self.assertEqual(e['example_evidence'][original], 'printed_textbook_example')
                self.assertEqual(len(e['examples_ar']), len(e['example_evidence']))
                self.assertEqual(e['antonyms'], [])
                for line in [e['meaning_ar'], e['usage_note_ar'], *e['grammar'],
                             *e['examples_ar'], *e['additional_meanings_ar'], *e['synonyms']]:
                    self.assertIsNone(re.search(r'[А-Яа-яЁё]', line))
                    self.assertEqual(line, N(line))
        hour = entries['l1u8_004']
        self.assertEqual(len(hour['additional_meanings_ar']), 5)
        self.assertIn(N('الْوَقْتُ الْحَاضِرُ فِي «قَضِيَّةُ السَّاعَةِ».'), hour['additional_meanings_ar'])
        self.assertEqual(sum(m.startswith('آلَةٌ') for m in hour['additional_meanings_ar']), 1)
        self.assertIn(8, {r['chapter'] for r in hour['book_references']})
        self.assertIn(3, {r['chapter'] for r in entries['l1u3_033']['book_references']})
