import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / 'assets/data'
def rows(name):
    return json.loads((D / name).read_text())['entries']

class Print367LeftTail(unittest.TestCase):
    def test_printed_vowel_is_retained_without_using_it_as_the_norm(self):
        a,b = rows('entries_bayna_print367_left_tail_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b)], [normalize('NFC', s) for s in ('هَدَّدَ','هَدَرَ')])
        self.assertEqual(b['source_provenance']['printed_present_conflict'], 'يَهْدُرُ')
        self.assertIn('يَهْدِرُ', b['grammar'][0])
        self.assertEqual(b['example_evidence'][0],'printed_source_example_with_vocalization_conflict')
        self.assertIn('تَهْدُرُ',b['examples_ar'][0])
        self.assertIn('يَهْدِرُ',b['examples_ar'][1])

    def test_cross_page_headword_keeps_both_ids_and_separates_sports_senses(self):
        for fn, key in [
            ('entries.json','l2u02_014'),
            ('entries_nouns_time_planning_20261026.json','editorial_time_20261026_097'),
        ]:
            x = next(a for a in rows(fn) if a['id']==key)
            p = x['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page'],p['printed_continuation_page'],p['pdf_continuation_page']), (367,370,368,371))
            self.assertEqual(x['example_evidence'][:2],['printed_source_example','printed_source_example'])
            self.assertTrue(any('إِصَابَةُ الْمَرْمَى' in s for s in x['additional_meanings_ar']))
            self.assertTrue(any('غَرَضٌ' in s for s in x['additional_meanings_ar']))
            self.assertFalse(x['antonyms'])
            if key=='l2u02_014':
                self.assertTrue(any(r.get('printed_glossary_position')==59 for r in x['book_references']))
