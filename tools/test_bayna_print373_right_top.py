import json
import unittest
from pathlib import Path
from unicodedata import normalize
D=Path(__file__).resolve().parents[1]/'assets/data'
F='entries_bayna_print373_right_top_20261217.json'
def rows(f): return json.loads((D/f).read_bytes())['entries']
def n(s): return normalize('NFC',s)

class Print373RightTop(unittest.TestCase):
    def test_five_functions_and_stable_textbook_id(self):
        w=next(x for x in rows('entries_bayna_textbook_v1u1_20261208.json') if x['id']=='bayna_textbook_v1u1_043')
        self.assertEqual(w['book_references'][0]['printed_glossary_position'],43)
        self.assertEqual(w['source_provenance']['printed_page'],373)
        self.assertEqual(w['source_provenance']['pdf_page'],376)
        self.assertEqual(w['example_evidence'][:5],['printed_source_example']*5)
        self.assertEqual(w['examples_ar'][2],n('سِرْتُ وَالشَّاطِئَ.'))
        self.assertEqual(len(w['additional_meanings_ar']),4)
        self.assertIn(n('ضَمِيرٌ مُتَّصِلٌ'),w['additional_meanings_ar'][-1])
    def test_independent_witnesses_and_quran_limits(self):
        rr=rows(F)
        self.assertEqual([x['arabic'] for x in rr],list(map(n,['وَاءَمَ','وَابِلٌ'])))
        verb,rain=rr
        self.assertEqual(verb['source_provenance']['printed_masdar'],n('مُوَاءَمَةٌ'))
        self.assertEqual(rain['examples_ar'][1],n('فَأَصَابَهُ وَابِلٌ فَتَرَكَهُ صَلْدًا'))
        self.assertEqual(rain['example_evidence'][1],'printed_quran_excerpt')
        self.assertIn('assets/data/'+F,json.loads((D/'corpus_manifest.json').read_bytes())['files'])
if __name__=='__main__': unittest.main()
