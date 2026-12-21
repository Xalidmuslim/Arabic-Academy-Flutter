import json
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1] / 'assets/data'


class Topic4SchoolClothesSleep(unittest.TestCase):
    def test_positions_32_to_34_preserve_attributions(self):
        main = json.loads((ROOT / 'entries.json').read_text())['entries']
        extra = json.loads((ROOT / 'entries_bayna_textbook_v1u4_20261209.json').read_text())['entries']
        cards = {e['id']: e for e in main + extra}
        for pos, wid, lesson, gloss, page, examples in (
            (32, 'l1u4_002', 104, 267, 310, ('وَمَتَى تَذْهَبُ إِلَى الْمَدْرَسَةِ؟',)),
            (33, 'bayna_textbook_v1u4_033', 106, 267, 334, ('سَأَغْسِلُ الْمَلَابِسَ.', 'سَأَكْوِي الْمَلَابِسَ.')),
            (34, 'l1u3_040', 104, 268, 350, ('هَلْ تَنَامُ بَعْدَ الصَّلَاةِ؟',)),
        ):
            with self.subTest(id=wid):
                e = cards[wid]
                ref, = (r for r in e['book_references']
                        if (r['book'], r.get('part'), r['chapter']) == (1, 1, 4))
                self.assertEqual((ref['printed_glossary_position'], ref['pdf_glossary_page'],
                                  ref['pdf_alphabetical_index_page'], ref['pdf_lesson_page']),
                                 (pos, 257, gloss, lesson))
                self.assertEqual(e['source_provenance']['printed_page'], page)
                self.assertEqual(len(e['examples_ar']), len(e['example_evidence']))
                for example in examples:
                    index = e['examples_ar'].index(normalize('NFC', example))
                    self.assertEqual(e['example_evidence'][index], 'printed_textbook_example')
                for t in (e['meaning_ar'], e['usage_note_ar'], *e['grammar'],
                          *e['examples_ar'], *e['synonyms'], *e['antonyms'],
                          *e['additional_meanings_ar']):
                    self.assertEqual(t, normalize('NFC', t))
                    self.assertNotRegex(t, r'[А-Яа-яЁё]')
        self.assertIn('printed_hadith_excerpt', cards['l1u3_040']['example_evidence'])
        self.assertEqual(cards['bayna_textbook_v1u4_033']['source_provenance']['cross_reference'], 'مَلْبَسٌ')
        self.assertNotIn('printed_source_example', cards['bayna_textbook_v1u4_033']['example_evidence'])
