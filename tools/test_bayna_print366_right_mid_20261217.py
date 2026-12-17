import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]
def read(file):
    return json.loads((ROOT/'assets/data'/file).read_text())['entries']

class Print366RightMiddle(unittest.TestCase):
    def test_two_roots_and_three_printed_senses_have_distinct_analyses(self):
        a,*_=read('entries_bayna_print366_right_mid_20261217.json')
        self.assertEqual(a['arabic'],'هَالَ')
        self.assertEqual(a['source_provenance']['verbs_in_print'],['هَالَ يَهُولُ','هَالَ يَهِيلُ'])
        self.assertEqual(a['example_evidence'],['printed_source_example']*3)
        self.assertEqual(len(a['additional_meanings_ar']),2)

    def test_printed_plural_error_does_not_change_significance_adjective(self):
        _,a,b,c,d=read('entries_bayna_print366_right_mid_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b,c,d)],
                         [normalize('NFC',x) for x in ('هَامٌ','هَامَ','هَامَّةٌ','هَامَةٌ')])
        self.assertEqual(a['source_provenance']['cross_reference'],'هَامَةٌ')
        self.assertEqual(a['source_provenance']['printed_headword'],normalize('NFC','هَامٌّ'))
        self.assertEqual(a['visual_verification']['status'],'printed_vocalization_conflict_requires_review')
        adj=next(x for x in read('entries_adjectives_context_20261025.json')
                 if x['id']=='ind_adjective_context_20261025_152')
        self.assertEqual(adj['arabic'],normalize('NFC','هَامٌّ'))
        self.assertNotIn('source_provenance',adj)
