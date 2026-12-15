"""Printed page 217 upper left: three restored witness links, no deleted IDs."""
import json
import unicodedata
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)

def get(file,key):
    return next(row for row in json.loads((D/file).read_text())['entries'] if row['id']==key)

class Print217LeftTopTest(unittest.TestCase):
    def test_scoped_restored_witnesses_and_example_boundaries(self):
        for file,key,h in [
            ('entries_verbs_nature_20261025.json','editorial_verbs_nature_20261025_040','طَلَعَ'),
            ('entries_bayna_textbook_v3u11_20261210.json','bayna_textbook_v3u11_036','طَلْعٌ'),
            ('entries_bayna_textbook_v4u05_20261211.json','bayna_textbook_v4u05_031','طَلْقٌ'),
        ]:
            row=get(file,key)
            self.assertEqual(row['arabic'],n(h))
            p=row['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page'],p['print_column'],p['print_segment']),
                             (217,221,'left','left_top'))
            self.assertEqual(len(row['examples_ar']),len(row['example_evidence']))
            if h=='طَلَعَ':
                self.assertIn(n('يَطْلُعُ'),row['grammar'][0])
                self.assertEqual(p['printed_verse_treatment'],'printed_poetic_phrase_without_historical_attribution')
            if h=='طَلْعٌ':
                self.assertEqual(p['quran_reference'],'50:10')
                self.assertEqual(row['examples_ar'][0],n('﴿وَالنَّخْلَ بَاسِقَاتٍ لَهَا طَلْعٌ نَضِيدٌ﴾'))
