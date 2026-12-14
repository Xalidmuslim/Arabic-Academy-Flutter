import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def get(f,i):return next(e for e in json.loads((D/f).read_text())['entries'] if e['id']==i)
class BaynaPrint171LeftOpenTest(unittest.TestCase):
    def test_sakh_has_distinct_printed_and_hadith_examples(self):
        a=get('entries_bayna_print171_left_open_20261214.json','bayna_print171_20261214_009')
        self.assertEqual(a['source_provenance']['printed_present'],'يَسُوخُ')
        self.assertIn(normalize('NFC','أَرْجُلُ فَرَسِ'),a['examples_ar'][0])
        self.assertIn(normalize('NFC','يَدَا فَرَسِي'),a['usage_note_ar'])
        self.assertEqual(a['example_evidence'][0],'printed_source_example')
    def test_existing_textbook_links_and_forms(self):
        a=get('entries_bayna_textbook_v3u15_20261208.json','bayna_textbook_v3u15_009')
        self.assertIn(a['book_reference'],a['book_references'])
        self.assertIn('رَاضٍ',a['antonyms'])
        e=get('entries_bayna_textbook_v2u09_20261210.json','bayna_textbook_v2u09_032')
        self.assertIn(e['book_reference'],e['book_references'])
        self.assertEqual(e['source_provenance']['printed_variant'],'سَخِينٌ')
        self.assertIn('بَارِدٌ',e['antonyms'])
