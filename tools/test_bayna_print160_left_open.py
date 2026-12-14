import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path('assets/data')
def get(file, ident):
    return next(e for e in json.loads((D/file).read_text())['entries'] if e['id']==ident)

class BaynaPrint160LeftOpenTest(unittest.TestCase):
    def test_rakana_keeps_print_and_recitation_distinct(self):
        a=get('entries_bayna_print160_left_open_20261214.json','bayna_print160_20261214_007')
        self.assertEqual(a['source_provenance']['printed_present'],'يَرْكُنُ')
        self.assertEqual(a['source_provenance']['quran_references'],['17:74','11:113'])
        self.assertIn('تَرْكَنُ',a['examples_ar'][1])
        self.assertTrue(a['examples_ar'][2].endswith(normalize('NFC','النَّارُ')))
    def test_rukub_preserves_reference_and_rakik_remains_distinct(self):
        b=get('entries_bayna_textbook_v3u10_20261210.json','bayna_textbook_v3u10_028')
        c=get('entries_bayna_print160_left_open_20261214.json','bayna_print160_20261214_009')
        self.assertEqual(b['source_provenance']['cross_reference'],'رَكِبَ')
        self.assertEqual(b['book_reference']['printed_glossary_position'],28)
        self.assertEqual(c['arabic'],'رَكِيكٌ')
