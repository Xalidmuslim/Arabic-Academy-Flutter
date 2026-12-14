import json
from pathlib import Path
import unittest

D=Path('assets/data')
def get(file, ident):
    return next(e for e in json.loads((D/file).read_text())['entries'] if e['id']==ident)
class BaynaPrint161CloseTest(unittest.TestCase):
    def test_sand_and_verb_keep_distinct_meaning(self):
        a=get('entries_nouns_environment_20261025.json','ind_noun_environment_20261026_068')
        b=get('entries_bayna_print161_right_close_20261214.json','bayna_print161_20261214_007')
        self.assertEqual((a['arabic'],b['arabic']),('رَمْلٌ','رَمَلَ'))
        self.assertTrue(a['source_provenance']['printed_colour_is_contextual'])
        self.assertEqual(b['source_provenance']['printed_masdars'],['رَمَلًا'])
    def test_eyelashes_plural_is_only_cross_reference_in_print(self):
        e=get('entries_bayna_print161_right_close_20261214.json','bayna_print161_20261214_008')
        self.assertEqual(e['source_provenance']['cross_reference'],'رِمْشٌ')
        self.assertEqual(e['example_evidence'],['editorial_example_i3rab_reviewed'])
