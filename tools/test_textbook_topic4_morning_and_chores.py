import json
import re
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1] / 'assets/data/entries.json'


class Topic4MorningAndChores(unittest.TestCase):
    def test_positions_19_to_22_preserve_card_ids_and_distinguish_examples(self):
        entries = {e['id']: e for e in json.loads(ROOT.read_text())['entries']}
        for position, wid, lesson, evidence, index, print_lexicon, sentence, antonym in (
            (19, 'l1u4_034', 109, 108, 265, 198, 'مَاذَا تَفْعَلُ فِي الصَّبَاحِ؟', 'مَسَاءٌ'),
            (20, 'l1u4_009', 109, 108, 265, 199, 'أَقْرَأُ صَحِيفَةً أَوْ كِتَابًا.', ''),
            (21, 'l1u4_001', 104, 104, 265, 203, 'هَلْ تَنَامُ بَعْدَ الصَّلَاةِ؟', ''),
            (22, 'l1u4_017', 106, 106, 266, 246, 'سَأَغْسِلُ الْمَلَابِسَ.', 'وَسَّخَ'),
        ):
            with self.subTest(id=wid):
                e = entries[wid]
                ref, = (r for r in e['book_references']
                        if (r['book'], r.get('part'), r['chapter']) == (1, 1, 4))
                self.assertEqual((ref['printed_glossary_position'], ref['pdf_glossary_page'],
                                  ref['pdf_lesson_page'], ref['pdf_alphabetical_index_page']),
                                 (position, 257, lesson, index))
                self.assertEqual(ref.get('additional_example_pdf_page', lesson), evidence)
                self.assertEqual(e['source_provenance']['printed_page'], print_lexicon)
                normalized = normalize('NFC', sentence)
                self.assertEqual(e['examples_ar'].count(normalized), 1)
                example_index = e['examples_ar'].index(normalized)
                self.assertEqual(e['example_evidence'][example_index], 'printed_textbook_example')
                self.assertEqual(len(e['examples_ar']), len(e['example_evidence']))
                if antonym:
                    self.assertTrue(e['antonyms'][0].startswith(normalize('NFC', antonym)))
                else:
                    self.assertEqual(e['antonyms'], [])
                for line in [e['meaning_ar'], e['usage_note_ar'], *e['grammar'],
                             *e['examples_ar'], *e['additional_meanings_ar'], *e['synonyms']]:
                    self.assertIsNone(re.search(r'[А-Яа-яЁё]', line))
                    self.assertEqual(line, normalize('NFC', line))
        self.assertEqual(entries['l1u4_034']['source_provenance']['print_segment'], 'right_bottom')
        self.assertEqual(entries['l1u4_009']['source_provenance']['print_segment'], 'left_middle')
