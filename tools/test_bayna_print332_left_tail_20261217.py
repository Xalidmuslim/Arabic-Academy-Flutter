import json
import unittest
import unicodedata as u
from pathlib import Path
D=Path('assets/data')
def read(p):
    data=json.loads((D/p).read_text())
    return data['entries'] if isinstance(data,dict) and 'entries' in data else data
class Print332LeftTail(unittest.TestCase):
    def test_striving_and_telephone_call_separated(self):
        a,b=read('entries_bayna_print332_left_tail_20261217.json')
        self.assertEqual((a['arabic'],b['arabic']),('مُكَافَحَةٌ','مُكَالَمَةٌ'))
        self.assertEqual(a['example_evidence'],['printed_source_example'])
        self.assertEqual(b['example_evidence'],['printed_source_example'])
    def test_location_preserves_exact_quote_and_links(self):
        x=next(x for x in read('entries_bayna_textbook_v1u16_20261209.json') if x['id']=='bayna_textbook_v1u16_043')
        self.assertEqual(x['source_provenance']['quran_reference'],'19:22')
        self.assertTrue(x['book_references'])
        self.assertEqual(x['example_evidence'][1],'printed_quran_full_verse')
        self.assertTrue(x['examples_ar'][1].endswith(u.normalize('NFC','مَكَانًا قَصِيًّا')))
