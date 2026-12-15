"""Printed p. 223 right: eight words, three new IDs, with old lesson links."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)
def data(f):return json.loads((D/f).read_text())
def row(f,k):return next(r for r in data(f)['entries'] if r['id']==k)
class Print223RightTest(unittest.TestCase):
    def test_exact_printed_passages_stable_ids_and_column_carryover(self):
        chunk='entries_bayna_print223_right_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(223,228,'right'))
        fam,adj,fault=obj['entries']
        self.assertEqual([x['arabic'] for x in obj['entries']],list(map(n,['عَائِلَةٌ','عَائِلِيٌّ','عَابَ'])))
        self.assertEqual([x['id'] for x in obj['entries']],[f'bayna_print223_20261215_{x}' for x in range(314,317)])
        self.assertIn('https://sunnah.com/muslim/43/1',fam['sources'])
        self.assertEqual(fault['examples_ar'][1],n('فَأَرَدْتُ أَنْ أَعِيبَهَا'))
        self.assertEqual(fault['source_provenance']['quran_reference'],'18:79')
        gain=row('entries_level4_draft_03_04.json','l4draft04_007')
        self.assertIn(n('لِلشَّخْصِ الرَّاجِعِ'),gain['additional_meanings_ar'][1])
        self.assertTrue(gain['book_references'])
        for f,k in [('entries_level4_draft_09_10.json','l4u10_012'),('entries_editorial_enrichment_l4.json','lexical_enrichment_013'),('entries_nouns_commerce_20261025.json','ind_noun_commerce_20261026_046')]:
            self.assertEqual(row(f,k)['arabic'],gain['arabic'])
        worship=row('entries_bayna_textbook_v4u11_20261211.json','bayna_textbook_v4u11_030')
        self.assertEqual(worship['examples_ar'][0],n('وَلَا أَنَا عَابِدٌ مَا عَبَدْتُمْ'))
        frown=row('entries_bayna_textbook_v3u15_20261208.json','bayna_textbook_v3u15_023')
        self.assertEqual(frown['source_provenance']['example_continuation_column'],'left')
        self.assertEqual(frown['examples_ar'][1],n('عَبَسَ وَتَوَلَّى'))
