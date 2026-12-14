import json
from pathlib import Path
import unittest

D=Path('assets/data')
def get(file, ident):
    return next(e for e in json.loads((D/file).read_text())['entries'] if e['id']==ident)
class BaynaPrint160LeftCloseTest(unittest.TestCase):
    def test_links_and_evidence_are_clear(self):
        f='entries_bayna_print160_left_close_20261214.json'
        a,b,c,d=json.loads((D/f).read_text())['entries']
        self.assertEqual([x['arabic'] for x in (a,b,c,d)],['رُمَاةٌ','رَامٍ','رِمَاحٌ','رُمْحٌ'])
        self.assertEqual(a['source_provenance']['cross_reference'],'رَامٍ')
        self.assertEqual(c['source_provenance']['cross_reference'],'رُمْحٌ')
        self.assertEqual(d['source_provenance']['printed_plurals'],['رِمَاحٌ'])
        self.assertTrue(b['source_provenance']['printed_example_present'])
    def test_ash_keeps_id_and_exact_verse_fragment(self):
        e=get('entries_advanced_ecology_20261025_b.json','editorial_earth_20261025_b_013')
        self.assertEqual(e['source_provenance']['quran_reference'],'14:18')
        self.assertTrue(e['examples_ar'][1].endswith('عَاصِفٍ'))
        self.assertNotIn('يَقْدِرُونَ',e['examples_ar'][1])
