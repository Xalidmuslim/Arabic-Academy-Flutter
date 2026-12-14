import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path('assets/data')
FILE='entries_bayna_print164_right_open_20261214.json'

class BaynaPrint164OpenTest(unittest.TestCase):
    def test_roar_is_distinct_from_visit_and_has_its_printed_verbal_noun(self):
        self.assertIn(FILE,(D/'corpus_manifest.json').read_text())
        a,b=json.loads((D/FILE).read_text())['entries']
        self.assertEqual((a['arabic'],b['arabic']),('زَأَرَ','زَئِيرٌ'))
        self.assertEqual(b['source_provenance']['cross_reference'],'زَأَرَ')
        self.assertEqual(a['source_provenance']['printed_present'],'يَزْأَرُ')
        self.assertEqual(a['example_evidence'][0],'printed_source_example')
    def test_excess_is_linked_to_existing_id_without_normative_weight_claim(self):
        rows=json.loads((D/'entries_adjectives_context_20261025.json').read_text())['entries']
        e=next(x for x in rows if x['id']=='ind_adjective_context_20261025_079')
        self.assertEqual(e['source_provenance']['printed_page'],164)
        self.assertEqual(e['source_provenance']['printed_plurals'],['زَوَائِدُ'])
        self.assertIn('٩٠',e['examples_ar'][0])
        self.assertIn(normalize('NFC', 'مِعْيَارًا صِحِّيًّا'),e['usage_note_ar'])
