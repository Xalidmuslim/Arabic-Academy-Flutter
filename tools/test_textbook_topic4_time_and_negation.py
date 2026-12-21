import json
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1] / 'assets/data/entries.json'


class Topic4TimeAndNegation(unittest.TestCase):
    def test_positions_28_to_31_use_the_checked_dialogues(self):
        cards = {e['id']: e for e in json.loads(ROOT.read_text())['entries']}
        for pos, wid, lesson, evidence, loc in (
            (28, 'l1u5_037', 104, 'لَا، لَا أَنَامُ بَعْدَ الصَّلَاةِ.', 289),
            (29, 'l1u4_035', 108, 'أَسْتَيْقِظُ مُبَكِّرًا.', 301),
            (30, 'l1u4_036', 108, 'أَسْتَيْقِظُ مُتَأَخِّرًا.', 301),
            (31, 'l1u4_024', 104, 'مَتَى تَسْتَيْقِظُ؟', 304),
        ):
            with self.subTest(id=wid):
                e = cards[wid]
                ref, = (r for r in e['book_references']
                        if (r['book'], r.get('part'), r['chapter']) == (1, 1, 4))
                self.assertEqual((ref['printed_glossary_position'], ref['pdf_glossary_page'],
                                  ref['pdf_alphabetical_index_page'], ref['pdf_lesson_page']),
                                 (pos, 257, 267, lesson))
                self.assertEqual(e['source_provenance']['printed_page'], loc)
                self.assertEqual(len(e['examples_ar']), len(e['example_evidence']))
                index = e['examples_ar'].index(normalize('NFC', evidence))
                self.assertEqual(e['example_evidence'][index], 'printed_textbook_example')
                for t in (e['meaning_ar'], e['usage_note_ar'], *e['grammar'],
                          *e['examples_ar'], *e['synonyms'], *e['antonyms'],
                          *e['additional_meanings_ar']):
                    self.assertEqual(t, normalize('NFC', t))
                    self.assertNotRegex(t, r'[А-Яа-яЁё]')
        self.assertIn(normalize('NFC', 'الثَّانِيَةُ تَنْفِي النَّوْمَ'), cards['l1u5_037']['grammar'][0])
        self.assertTrue(cards['l1u4_035']['antonyms'][0].startswith(normalize('NFC', 'مُتَأَخِّرًا')))
        self.assertTrue(cards['l1u4_036']['antonyms'][0].startswith(normalize('NFC', 'مُبَكِّرًا')))
        self.assertEqual(len(cards['l1u4_024']['additional_meanings_ar']), 1)
