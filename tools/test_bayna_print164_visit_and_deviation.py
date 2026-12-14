import json
from pathlib import Path
import unittest

D=Path('assets/data')
FILE='entries_bayna_print164_left_open_20261214.json'

class BaynaPrint164VisitDeviationTest(unittest.TestCase):
    def test_visit_preserves_id_and_cross_column_quote(self):
        v=next(x for x in json.loads((D/'entries.json').read_text())['entries'] if x['id']=='l1u11_021')
        self.assertEqual(v['source_provenance']['print_column'],'right')
        self.assertEqual(v['source_provenance']['continuation_column'],'left')
        self.assertEqual(v['book_reference']['chapter'],11)
        self.assertEqual(v['example_evidence'].count('printed_source_example'),2)
        self.assertIn('بِالْآخِرَةِ',v['examples_ar'][1])
    def test_deviation_does_not_conflate_present_vowels(self):
        self.assertIn(FILE,(D/'corpus_manifest.json').read_text())
        v,=json.loads((D/FILE).read_text())['entries']
        self.assertEqual(v['arabic'],'زَاغَ')
        self.assertIn('page164',v['source_group'])
        self.assertEqual(v['source_provenance']['printed_present'],'يَزُوغُ')
        self.assertTrue(any('يَزِغْ' in x for x in v['examples_ar']))
        self.assertTrue(any('اِسْتَقَامَ' in x for x in v['antonyms']))
