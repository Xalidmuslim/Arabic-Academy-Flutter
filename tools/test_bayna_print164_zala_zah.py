import json
from pathlib import Path
import unittest

D=Path('assets/data')

class BaynaPrint164ZalaZahTest(unittest.TestCase):
    def test_defective_and_complete_verbs_share_one_print_headword(self):
        v=next(x for x in json.loads((D/'entries.json').read_text())['entries'] if x['id']=='l1u14_018')
        self.assertEqual(v['source_provenance']['printed_present'],'يَزُولُ')
        self.assertEqual(v['source_provenance']['quran_reference'],'11:118')
        self.assertTrue(any('يَزَالُ' in x for x in v['grammar']))
        self.assertEqual(v['example_evidence'].count('printed_source_example'),6)
        self.assertEqual(v['book_reference']['chapter'],14)
    def test_bright_is_only_a_cross_reference_in_print(self):
        v=next(x for x in json.loads((D/'entries_adjectives_material_20261025.json').read_text())['entries'] if x['id']=='ind_adjective_material_20261025_042')
        self.assertEqual(v['source_provenance']['cross_reference'],'زَهَا')
        self.assertNotIn('printed_source_example',v['example_evidence'])
        self.assertTrue(any('بَاهِتٌ' in x for x in v['antonyms']))
