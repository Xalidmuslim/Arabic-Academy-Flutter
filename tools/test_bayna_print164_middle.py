import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path('assets/data')
FILE='entries_bayna_print164_right_middle_20261214.json'

class BaynaPrint164MiddleTest(unittest.TestCase):
    def test_headwords_and_cross_reference(self):
        self.assertIn(FILE,(D/'corpus_manifest.json').read_text())
        a,b,d=json.loads((D/FILE).read_text())['entries']
        self.assertEqual((a['arabic'],b['arabic'],d['arabic']),('زَائِلٌ','زَاخِرٌ','زَادٌ'))
        self.assertEqual(b['source_provenance']['cross_reference'],'زَخَرَ')
        self.assertNotIn('printed_source_example', b['example_evidence'])
        self.assertEqual(d['source_provenance']['printed_page'],164)
        self.assertIn('أَزْوِدَةٌ',d['grammar'][0])
    def test_distinct_verb_keeps_legacy_id_and_lesson(self):
        rows=json.loads((D/'entries.json').read_text())['entries']
        v=next(x for x in rows if x['id']=='l1u15_036')
        self.assertEqual(v['source_provenance']['printed_present'],'يَزِيدُ')
        self.assertEqual(v['book_reference']['chapter'],15)
        self.assertEqual(v['examples_ar'][-1], normalize('NFC','زَادَ وَزْنِي هَذَا الشَّهْرَ.'))
        self.assertEqual(v['example_evidence'].count('printed_source_example'),3)
        self.assertTrue(any('نَقَصَ' in x for x in v['antonyms']))
