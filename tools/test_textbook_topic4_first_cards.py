import json
import re
import unittest
from pathlib import Path


class Topic4FirstCards(unittest.TestCase):
    def test_exact_textbook_examples_are_not_editorial_or_dictionary_examples(self):
        for file, card_id, pos, printed, example, preceding in (
            ('entries.json', 'l1u4_012', 1, 82, 'أَسْتَيْقِظُ عِنْدَ الْفَجْرِ.',
             ['printed_source_example'] * 3),
            ('entries_bayna_scan_verified_20261112.json', 'bayna_scan_v1_394',
             2, 84, 'أَنَا سَأَغْسِلُ الْأَطْبَاقَ.',
             ['editorial_example_i3rab_reviewed'] * 2),
            ('entries_bayna_print35_20261206.json', 'bayna_print35_20261206_013',
             3, 86, 'أَقْرَأُ صَحِيفَةً أَوْ كِتَابًا.',
             ['printed_source_example'] * 3),
        ):
            with self.subTest(card_id=card_id):
                data = json.loads((Path('assets/data') / file).read_text())
                card, = (c for c in data['entries'] if c['id'] == card_id)
                matches = [i for i, value in enumerate(card['examples_ar'])
                           if value == example]
                self.assertEqual(matches, [len(preceding)])
                offset = matches[0]
                self.assertEqual(card['example_evidence'][:offset], preceding)
                self.assertEqual(card['example_evidence'][offset],
                                 'printed_textbook_example')
                refs = [r for r in card['book_references']
                        if (r['book'], r.get('part'), r['chapter']) == (1, 1, 4)]
                ref, = (r for r in refs if
                        r['source_type'] == 'print_textbook_index_position')
                self.assertEqual(ref['printed_glossary_position'], pos)
                self.assertEqual(ref['pdf_glossary_page'], 257)
                self.assertEqual(ref['printed_lesson_page'], printed)
                self.assertEqual(ref['pdf_lesson_page'], printed + 22)
                self.assertIn(f'.pdf#page={printed + 22}',
                              ''.join(card['sources']))
                self.assertNotIn('order_note', ref)
                self.assertNotIn('official_end_glossary_checked', ref)
                self.assertEqual(len(card['example_evidence']),
                                 len(card['examples_ar']))
                for value in (card['grammar'] + card['examples_ar']
                              + [card['usage_note_ar'], card['meaning_ar']]):
                    self.assertIsNone(re.search(r'[А-Яа-яЁё]', value))
                if pos in (2, 3):
                    self.assertEqual(card['antonyms'], [])
                dictionary_pages = [(49, 53), (17, 21), (35, 39)]
                self.assertEqual((card['source_provenance']['printed_page'],
                                  card['source_provenance']['pdf_page']),
                                 dictionary_pages[pos - 1])
