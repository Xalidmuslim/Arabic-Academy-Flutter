import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print354RightTop(unittest.TestCase):
    def test_assignment_and_palm_ref(self):
        a,=rows('entries_bayna_print354_right_top_20261217.json')
        self.assertEqual(a['arabic'],n('نَدْبٌ'))
        self.assertIn(n('تَشْيِيدِ الْمَصْنَعِ'),a['examples_ar'][0])
        b=next(x for x in rows('entries_editorial_agriculture_20261026.json') if x['id']=='editorial_agriculture_20261026_122')
        self.assertEqual(b['source_provenance']['cross_reference'],n('نَخْلَةٌ'))
    def test_distinct_adhan_and_full_verse(self):
        a=next(x for x in rows('entries_bayna_textbook_v2u07_20261210.json') if x['id']=='bayna_textbook_v2u07_050')
        self.assertEqual(a['example_evidence'][2],'printed_quran_full_verse')
        self.assertEqual(a['source_provenance']['quran_reference'],'19:3')
        self.assertTrue(any(x.startswith(n('أَذَانٌ')) for x in a['synonyms']))
