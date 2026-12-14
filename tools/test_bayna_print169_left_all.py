import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def n(s): return normalize('NFC',s)
class BaynaPrint169LeftAllTest(unittest.TestCase):
    def test_oil_singular_plural_and_adornment_excerpt(self):
        name='entries_bayna_print169_left_all_20261214.json'
        self.assertIn('assets/data/'+name,json.loads((D/'corpus_manifest.json').read_text())['files'])
        a,c=json.loads((D/name).read_text())['entries']
        self.assertEqual([x['arabic'] for x in (a,c)],list(map(n,['زَيْتٌ','زُيُوتٌ'])))
        self.assertEqual(a['source_provenance']['printed_plural'],n('زُيُوتٌ'))
        self.assertEqual(c['source_provenance']['cross_reference'],n('زَيْتٌ'))
        b=next(x for x in json.loads((D/'entries_bayna_textbook_v4u12_20261212.json').read_text())['entries'] if x['id']=='bayna_textbook_v4u12_027')
        self.assertTrue(b['book_references'])
        self.assertEqual(b['source_provenance']['quran_reference'],'24:31')
        self.assertEqual(b['examples_ar'][1],n('وَلَا يُبْدِينَ زِينَتَهُنَّ إِلَّا لِبُعُولَتِهِنَّ أَوْ آبَائِهِنَّ'))
        for row in (a,b,c):
            v=row['source_provenance'];self.assertEqual((v['printed_page'],v['pdf_page'],v['print_column']),(169,173,'left'))
