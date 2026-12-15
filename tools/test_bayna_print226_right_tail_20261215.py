"""Printed p. 226: carryover, exact forms and limits of attributed examples."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
def n(x):
    return unicodedata.normalize('NFC',x)
class Print226TailTest(unittest.TestCase):
    def test_exact_print_and_attribution(self):
        chunk='entries_bayna_print226_right_tail_20261215.json'
        manifest=json.loads((D/'corpus_manifest.json').read_text())
        self.assertIn(f'assets/data/{chunk}',manifest['files'])
        obj=json.loads((D/chunk).read_text())
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(226,231,'right'))
        a,b,c,d,e=obj['entries']
        self.assertEqual([x['arabic'] for x in (a,b,c,d,e)],list(map(n,['عَامِّيَّةٌ','عَانَةٌ','عَانَدَ','عَانِسٌ','عَانَقَ'])))
        self.assertIn(n('فُصْحَى'),a['antonyms'][0])
        self.assertEqual(b['example_evidence'],['printed_source_example'])
        self.assertEqual(c['source_provenance']['cross_reference'],n('عَنَدَ'))
        self.assertIn(n('عَوَانِسُ'),d['grammar'][0])
        self.assertIn(n('الْمُذَكَّرُ وَالْمُؤَنَّثُ'),d['grammar'][0])
        self.assertEqual(d['example_evidence'],['editorial_example_i3rab_reviewed'])
        self.assertEqual(e['example_evidence'],['editorial_example_i3rab_reviewed'])
        self.assertIn(n('عِنَاقٌ'),e['grammar'][0])
