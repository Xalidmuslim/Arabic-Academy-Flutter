import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def get(f,i):return next(e for e in json.loads((D/f).read_text())['entries'] if e['id']==i)
class BaynaPrint171LeftLastTest(unittest.TestCase):
    def test_existing_id_quote_and_plural(self):
        a=get('entries_bayna_textbook_v3u12_20261210.json','bayna_textbook_v3u12_028')
        self.assertIn(a['book_reference'],a['book_references'])
        self.assertEqual(a['source_provenance']['quran_reference'],'21:90 (excerpt)')
        self.assertEqual(a['examples_ar'][1],normalize('NFC','إِنَّهُمْ كَانُوا يُسَارِعُونَ فِي الْخَيْرَاتِ'))
        f='entries_bayna_print171_left_last_20261214.json'
        a=get(f,'bayna_print171_20261214_016')
        self.assertEqual(a['source_provenance']['printed_plural'],'سَوَارٍ')
        self.assertEqual(a['source_provenance']['printed_plural_definite'],normalize('NFC','السَّوَارِي'))
        a=get(f,'bayna_print171_20261214_017')
        self.assertEqual(a['source_provenance']['printed_present'],'يَسُوسُ')
