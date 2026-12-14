import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path('assets/data')
def n(text):
    return normalize('NFC',text)

class BaynaPrint166RightEndTest(unittest.TestCase):
    def test_wedding_news_and_cross_column_pavement_article(self):
        manifest=json.loads((D/'corpus_manifest.json').read_text())
        name='entries_bayna_print166_right_end_cross_column_20261214.json'
        self.assertIn('assets/data/'+name,manifest['files'])
        a,b=json.loads((D/name).read_text())['entries']
        self.assertEqual([a['arabic'],b['arabic']],list(map(n,['زَفَّ','زِفْتٌ'])))
        self.assertEqual(a['source_provenance']['printed_present'],n('يَزُفُّ'))
        self.assertEqual(a['example_evidence'][:2],['printed_source_example']*2)
        self.assertEqual(a['examples_ar'][1],n('زُفَّتِ الْعَرُوسُ إِلَى زَوْجِهَا فِي احْتِفَالٍ كَبِيرٍ.'))
        self.assertEqual(b['source_provenance']['print_continues_in'],'left_column_same_page')
        self.assertEqual(b['examples_ar'][0],n('يُفَضِّلُ النَّاسُ الْقِيَادَةَ عَلَى الزِّفْتِ، لَا عَلَى التُّرَابِ.'))
        for x in (a,b):
            self.assertEqual(x['book_references'],[])
            p=x['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page'],p['print_column']),(166,170,'right'))
