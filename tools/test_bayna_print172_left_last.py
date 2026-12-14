import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def get(f,i):return next(e for e in json.loads((D/f).read_text())['entries'] if e['id']==i)
class BaynaPrint172LeftLastTest(unittest.TestCase):
    def test_existing_ids_and_close_headwords(self):
        a=get('entries_bayna_textbook_v3u06_20261210.json','bayna_textbook_v3u06_029')
        self.assertIn(a['book_reference'],a['book_references'])
        self.assertEqual(a['source_provenance']['quran_reference'],'37:141')
        self.assertEqual(a['examples_ar'][1],normalize('NFC','فَسَاهَمَ فَكَانَ مِنَ الْمُدْحَضِينَ'))
        a=get('entries_bayna_print172_left_last_20261214.json','bayna_print172_20261214_013')
        self.assertEqual(a['source_provenance']['printed_present'],'يُسَاوِرُ')
        self.assertIn(normalize('NFC','سَاوَرَتْهُ الشُّكُوكُ'),a['examples_ar'][0])
        b=get('entries_verbs_social_20261025.json','editorial_verbs_social_20261025_071')
        self.assertEqual(b['source_provenance']['printed_present'],'يُسَاوِمُ')
        self.assertNotEqual(a['arabic'],b['arabic'])
