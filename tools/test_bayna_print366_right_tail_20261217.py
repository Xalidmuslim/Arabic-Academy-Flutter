import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]
def read(file):
    return json.loads((ROOT/'assets/data'/file).read_text())['entries']

class Print366RightTail(unittest.TestCase):
    def test_right_tail_keeps_print_and_derivative_evidence_separate(self):
        first,last=read('entries_bayna_print366_right_tail_20261217.json')
        self.assertEqual([x['arabic'] for x in (first,last)],['هَامِدٌ','هَانَ'])
        self.assertEqual(first['source_provenance']['quran_reference'],'22:5')
        self.assertEqual(last['source_provenance']['quran_reference'],'43:52')
        self.assertEqual(last['source_provenance']['example_scan_columns'],['right','left'])
        self.assertIn('هَوْنٌ',last['grammar'][0])
        self.assertIn('هُونٌ',last['grammar'][0])
        self.assertEqual(last['example_evidence'],['printed_source_example']*2)

    def test_margin_reuses_both_ids_without_attributing_editorial_examples_to_print(self):
        pairs=(('entries_advanced_research_editing_20261025.json','l4independent_20261025_a_030'),
               ('entries_nouns_education_20261025.json','ind_noun_education_20261025_035'))
        for fn,i in pairs:
            row=next(x for x in read(fn) if x['id']==i)
            self.assertEqual(row['source_provenance']['printed_page'],366)
            self.assertEqual(row['examples_ar'][0],normalize('NFC','اِقْرَأِ التَّعْلِيقَ فِي الْهَامِشِ.'))
            self.assertEqual(row['example_evidence'],['printed_source_example','editorial_example_i3rab_reviewed'])
            self.assertEqual(row['book_references'],[])
