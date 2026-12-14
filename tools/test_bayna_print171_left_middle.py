import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def get(f,i):return next(e for e in json.loads((D/f).read_text())['entries'] if e['id']==i)
class BaynaPrint171LeftMiddleTest(unittest.TestCase):
    def test_existing_forms_and_printed_variant(self):
        a=get('entries_bayna_textbook_v3u09_20261210.json','bayna_textbook_v3u09_028')
        self.assertIn(a['book_reference'],a['book_references'])
        self.assertEqual(a['source_provenance']['printed_verbal_nouns'],['سِيَادَةً','سُؤْدُدًا'])
        b=get('entries_bayna_print171_left_middle_20261214.json','bayna_print171_20261214_014')
        self.assertEqual(b['source_provenance']['printed_plural'],'سَدَنَةٌ')
        self.assertIn('بَنِي شَيْبَةَ',b['examples_ar'][0])
        self.assertIn('بَنِي طَلْحَةَ',b['usage_note_ar'])
        c=get('entries_verbs_nature_20261025.json','editorial_verbs_nature_20261025_001')
        self.assertEqual(c['source_provenance']['printed_present'],'يَسِيرُ')
        self.assertIn(normalize('NFC','لَمْ يَسْتَطِعِ الْمَشْيَ'),c['examples_ar'][0])
