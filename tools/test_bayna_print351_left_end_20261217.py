import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print351LeftEnd(unittest.TestCase):
    def test_related_noun_adjective_and_cross_page_head(self):
        a,=rows('entries_bayna_print351_left_end_20261217.json')
        self.assertEqual(a['arabic'],n('نَبَوِيٌّ'))
        b=next(x for x in rows('entries_bayna_textbook_v4u11_20261211.json') if x['id']=='bayna_textbook_v4u11_042')
        c=next(x for x in rows('entries_level2_11_12.json') if x['id']=='l2u11_010')
        self.assertEqual(b['example_evidence'][1],'printed_quran_excerpt')
        self.assertEqual(b['source_provenance']['quran_reference'],'57:26')
        self.assertEqual(c['source_provenance']['continuation_printed_page'],352)
        self.assertEqual(c['example_evidence'][1],'printed_quran_full_verse')
