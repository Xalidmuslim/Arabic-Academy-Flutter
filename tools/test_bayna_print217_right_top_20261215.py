"""Printed page 217 first six entries, preserving kit and pupil IDs."""
import json
import unicodedata
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)

def get(file,key):
    return next(row for row in json.loads((D/file).read_text())['entries'] if row['id']==key)

class Print217RightTopTest(unittest.TestCase):
    def test_scoped_restored_ids_and_polysemy(self):
        chunk='entries_bayna_print217_right_top_20261215.json'
        self.assertIn(f'assets/data/{chunk}',json.loads((D/'corpus_manifest.json').read_text())['files'])
        obj=json.loads((D/chunk).read_text())
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(217,221,'right'))
        rows=obj['entries']
        self.assertEqual([(r['id'],r['arabic']) for r in rows],[
            (f'bayna_print217_20261215_{i}',n(h)) for i,h in enumerate(['طَقْمٌ','طُقُوسٌ','طُقُومٌ','طَلٌّ','طُلَّابٌ'],265)])
        self.assertEqual(rows[2]['source_provenance']['cross_reference'],n('طَقْمٌ'))
        self.assertEqual(rows[3]['source_provenance']['quran_reference'],'2:265')
        self.assertEqual(rows[3]['examples_ar'][0],n('﴿فَإِنْ لَمْ يُصِبْهَا وَابِلٌ فَطَلٌّ﴾'))
        self.assertEqual(rows[4]['source_provenance']['cross_reference'],n('طَالِبٌ'))
        weather=get('entries_nouns_environment_20261025.json','ind_noun_environment_20261026_004')
        self.assertEqual(weather['source_provenance']['printed_page'],217)
        self.assertEqual(weather['arabic'],n('طَقْسٌ'))
        self.assertEqual(get('entries.json','demo7')['arabic'],n('طَالِبٌ'))
        self.assertEqual(get('entries_bayna_print15_19_restored_20261121.json',
                             'bayna_print15_19_restored_20261121_002')['arabic'],n('أَطْقُمٌ'))
