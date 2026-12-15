"""Printed p. 225 left: established IDs, contrastive vocalization, and Quran."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)
def data(f):return json.loads((D/f).read_text())
def row(f,k):return next(r for r in data(f)['entries'] if r['id']==k)
class Print225LeftTest(unittest.TestCase):
    def test_scoped_existing_headwords_and_their_quote_boundaries(self):
        for f,k,h in [
            ('entries_bayna_textbook_v2u12_20261210.json','bayna_textbook_v2u12_034','عَالٍ'),
            ('entries.json','l2u01_035','عَالَجَ'),
            ('entries_level3_05_06.json','l3u06_008','عَالِمٌ'),
            ('entries_level2_09_10.json','l2u09_001','عَالَمٌ'),
            ('entries_adjectives_context_20261025.json','ind_adjective_context_20261025_165','عَالَمِيٌّ'),
            ('entries_adjectives_context_20261025.json','ind_adjective_context_20261025_033','عَامٌّ'),
            ('entries.json','l1u3_028','عَامٌ'),
        ]:
            e=row(f,k)
            self.assertEqual(e['arabic'],n(h))
            p=e['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page'],p['print_column']),(225,230,'left'))
        self.assertEqual(e['source_provenance']['example_continuation_pdf_page'],231)
        scholar=row('entries_level3_05_06.json','l3u06_008')
        self.assertEqual(scholar['source_provenance']['quran_reference'],['29:43','35:28'])
        self.assertEqual(scholar['examples_ar'][2],n('إِنَّمَا يَخْشَى اللَّهَ مِنْ عِبَادِهِ الْعُلَمَاءُ'))
        self.assertIn(n('«اللَّهَ» مَفْعُولٌ بِهِ'),scholar['usage_note_ar'])
        self.assertEqual(row('entries_level2_09_10.json','l2u09_001')['examples_ar'][0],n('يَا مُوسَى إِنِّي أَنَا اللَّهُ رَبُّ الْعَالَمِينَ'))
