import json
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1] / 'assets/data/entries.json'


class Topic4DoingAndBooks(unittest.TestCase):
    def test_positions_23_to_27_keep_source_kinds_distinct(self):
        cards = {e['id']: e for e in json.loads(ROOT.read_text())['entries']}
        expected = (
            (23, 'l1u4_013', 104, 104, 259, 'مَاذَا تَفْعَلُ بَعْدَ الصَّلَاةِ؟'),
            (24, 'demo0', 108, 108, 280, 'أُصَلِّي الْجُمُعَةَ فِي الْمَسْجِدِ الْكَبِيرِ.'),
            (25, 'demo2', 109, 108, 280, 'أَقْرَأُ صَحِيفَةً أَوْ كِتَابًا.'),
            (26, 'l1u4_016', 106, 106, 287, 'سَأَكْنُسُ غُرْفَةَ الْجُلُوسِ.'),
            (27, 'l1u4_018', 106, 106, 288, 'سَأَكْوِي الْمَلَابِسَ.'),
        )
        for pos, wid, lesson, evidence, lexicon, example in expected:
            with self.subTest(id=wid):
                e = cards[wid]
                ref, = (r for r in e['book_references']
                        if (r['book'], r.get('part'), r['chapter']) == (1, 1, 4))
                self.assertEqual((ref['printed_glossary_position'], ref['pdf_glossary_page'],
                                  ref['pdf_alphabetical_index_page'], ref['pdf_lesson_page']),
                                 (pos, 257, 266, lesson))
                self.assertEqual(ref.get('additional_example_pdf_page', lesson), evidence)
                self.assertEqual(e['source_provenance']['printed_page'], lexicon)
                self.assertEqual(len(e['examples_ar']), len(e['example_evidence']))
                index = e['examples_ar'].index(normalize('NFC', example))
                self.assertEqual(e['example_evidence'][index], 'printed_textbook_example')
                for t in (e['meaning_ar'], e['usage_note_ar'], *e['grammar'],
                          *e['examples_ar'], *e['synonyms'], *e['antonyms'],
                          *e['additional_meanings_ar']):
                    self.assertEqual(t, normalize('NFC', t))
                    self.assertNotRegex(t, r'[А-Яа-яЁё]')
        self.assertIn(normalize('NFC', 'فَعْلٌ'), ' '.join(cards['l1u4_013']['grammar']))
        self.assertEqual(len(cards['demo2']['additional_meanings_ar']), 2)
        self.assertIn(normalize('NFC', 'مَكْوِيٌّ'), ' '.join(cards['l1u4_018']['grammar']))
        self.assertEqual(cards['l1u4_018']['antonyms'], [])
