import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print350LeftBottom(unittest.TestCase):
    def test_existing_nala_and_nama(self):
        for f,k in [('entries.json','l1u3_040'),('entries_level3_07_08.json','l3u07_028')]:
            a=next(x for x in rows(f) if x['id']==k)
            self.assertEqual(a['example_evidence'][2],'printed_hadith_excerpt')
            self.assertEqual(a['source_provenance']['print_segment'],'bottom')
        a=next(x for x in rows('entries_bayna_textbook_v2u08_20261210.json') if x['id']=='bayna_textbook_v2u08_049')
        self.assertIn(n('نَالَتِ الْبِلَادُ'),a['examples_ar'][1])
    def test_homograph_and_distinct_historical_wording(self):
        a,b=rows('entries_bayna_print350_left_bottom_20261217.json')
        self.assertEqual(a['source_provenance']['cross_reference'], 'نَمَا')
        self.assertEqual(a['arabic'],n('نَامٍ'))
        self.assertEqual(b['example_evidence'][2],'printed_historical_report_wording_distinct_from_control')
        self.assertIn(n('الَّذِي نَزَلَ عَلَى مُوسَى'),b['examples_ar'][2])
