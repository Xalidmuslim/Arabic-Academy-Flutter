import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print342RightTop(unittest.TestCase):
    def test_prevention_keeps_reference_and_exact_excerpt(self):
        e=next(x for x in rows('entries_bayna_textbook_v2u06_20261210.json') if x['id']=='bayna_textbook_v2u06_060')
        self.assertTrue(e['book_references'])
        self.assertEqual(e['source_provenance']['quran_reference'],'21:43')
        self.assertEqual(e['examples_ar'][1],n('أَمْ لَهُمْ آلِهَةٌ تَمْنَعُهُمْ مِنْ دُونِنَا'))
        self.assertEqual(e['example_evidence'][1],'printed_quran_excerpt')
    def test_source_has_three_missing_headwords_and_existing_port(self):
        r=rows('entries_bayna_print342_right_top_20261217.json')
        self.assertEqual([x['arabic'] for x in r],[n(x) for x in ('مَنَعَةٌ','مُنَغِّصَاتٌ','مَنْفُوخٌ')])
        self.assertIn('مَنْعَةٌ',r[0]['grammar'][0])
        e=next(x for x in rows('entries_nouns_technology_20261025.json') if x['id']=='ind_noun_technology_20261026_020')
        self.assertEqual(e['source_provenance']['pdf_page'],345)
        self.assertIn(n('نَظَّفَ الْفَنِّيُّ مَنْفَذَ الْجِهَازِ.'),e['examples_ar'])
