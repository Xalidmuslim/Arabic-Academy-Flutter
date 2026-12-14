import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path('assets/data')

class BaynaPrint162RuidTest(unittest.TestCase):
    def test_existing_forms_keep_textbook_links_and_gain_exact_crossrefs(self):
        for f, i, h in (
            ('entries_level3_13_14.json','l3u14_026','رَوَى'),
            ('entries_level2_15_16.json','l2u16_008','رِيحٌ'),
        ):
            e=next(e for e in json.loads((D/f).read_text())['entries'] if e['id']==i)
            self.assertEqual(e['source_provenance']['cross_reference'],h)
            self.assertEqual(e['source_provenance']['printed_page'],162)
            self.assertEqual(len(e['book_references']),2)
    def test_delay_and_a_little_are_distinct(self):
        e,=json.loads((D/'entries_bayna_print162_left_ruid_20261214.json').read_text())['entries']
        self.assertEqual(e['arabic'],'رُوَيْدًا')
        self.assertEqual(e['source_provenance']['quran_reference'],'86:17')
        self.assertEqual(e['examples_ar'][1],normalize('NFC','فَمَهِّلِ الْكَافِرِينَ أَمْهِلْهُمْ رُوَيْدًا'))
        self.assertEqual(e['example_evidence'][1],'printed_quran_excerpt')
