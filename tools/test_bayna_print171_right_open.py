import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def get(f,i):return next(e for e in json.loads((D/f).read_text())['entries'] if e['id']==i)
class BaynaPrint171RightOpenTest(unittest.TestCase):
    def test_saba_and_valid_textbook_ids_and_distinct_homographs(self):
        a=get('entries_bayna_print171_right_open_20261214.json','bayna_print171_20261214_001')
        self.assertEqual(a['source_provenance']['printed_present'],'يَسِيبُ')
        self.assertIn(normalize('NFC','فَسَابَ وَضَاعَ مُسْتَقْبَلُهُ'),a['examples_ar'][0])
        b=get('entries_bayna_textbook_v1u6_20261209.json','bayna_textbook_v1u6_013')
        self.assertIn(b['book_reference'],b['book_references'])
        self.assertIn(normalize('NFC','شَهْرُ رَجَبٍ'),b['examples_ar'][0])
        v=get('entries.json','l2u02_035')
        n=get('entries_adjectives_context_20261025.json','ind_adjective_context_20261025_002')
        self.assertNotEqual(v['arabic'],n['arabic'])
        self.assertEqual(v['source_provenance']['printed_present'],'يُسَابِقُ')
        self.assertEqual(n['source_provenance']['cross_reference'],'سَبَقَ')
        self.assertIn('Abu Dawud 2578',v['source_provenance']['hadith_witness'])
