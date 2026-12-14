import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def get(f,i):return next(e for e in json.loads((D/f).read_text())['entries'] if e['id']==i)
class BaynaPrint170RightCloseTest(unittest.TestCase):
    def test_derivation_quran_and_existing_textbook_links(self):
        for name,id in [('v4u02_20261211','bayna_textbook_v4u02_038'),('v4u12_20261212','bayna_textbook_v4u12_028'),('v4u09_20261211','bayna_textbook_v4u09_026')]:
            e=get('entries_bayna_textbook_'+name+'.json',id)
            self.assertEqual(e['source_provenance']['printed_page'],170)
            self.assertIn(e['book_reference'],e['book_references'])
        v=get('entries_bayna_print170_right_close_20261214.json','bayna_print170_20261214_005')
        self.assertEqual(v['source_provenance']['printed_present'],'يَسْأَمُ')
        self.assertIn(normalize('NFC','سَئِمَ لَبِيدٌ مِنْ طُولِ الْحَيَاةِ.'),v['examples_ar'])
        q=get('entries_bayna_textbook_v4u12_20261212.json','bayna_textbook_v4u12_028')
        self.assertEqual(q['source_provenance']['quran_reference'],'63:2')
        self.assertEqual(q['example_evidence'][1],'printed_quran_excerpt')
        e=get('entries_bayna_textbook_v4u09_20261211.json','bayna_textbook_v4u09_026')
        self.assertEqual(e['source_provenance']['printed_headword'],'سَائِدٌ')
        self.assertEqual(e['source_provenance']['printed_verbal_example'],'سَادَ')
