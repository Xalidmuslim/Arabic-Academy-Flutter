import json
from pathlib import Path
import unittest

D=Path('assets/data')
FILE='entries_bayna_print164_left_close_20261214.json'

class BaynaPrint164CloseTest(unittest.TestCase):
    def test_existing_corner_and_geometry_are_separate(self):
        rows=json.loads((D/'entries_bayna_textbook_v2u04_20261210.json').read_text())['entries']
        v=next(x for x in rows if x['id']=='bayna_textbook_v2u04_023')
        self.assertEqual(v['book_reference']['printed_glossary_position'],23)
        self.assertEqual(v['source_provenance']['printed_page'],164)
        self.assertEqual(v['example_evidence'].count('printed_source_example'),2)
        self.assertTrue(any('شُعَاعَانِ' in x for x in v['additional_meanings_ar']))
    def test_angels_and_foam_have_precise_evidence(self):
        self.assertIn(FILE,(D/'corpus_manifest.json').read_text())
        a,b=json.loads((D/FILE).read_text())['entries']
        self.assertEqual((a['arabic'],b['arabic']),('زَبَانِيَةٌ','زَبَدٌ'))
        self.assertEqual(a['source_provenance']['quran_reference'],'96:17–18')
        self.assertEqual(b['source_provenance']['continuation_pdf_page'],169)
        self.assertEqual(b['source_provenance']['printed_plurals'],['أَزْبَادٌ'])
        self.assertTrue(b['examples_ar'][1].endswith('اللَّهُ الْأَمْثَالَ'))
