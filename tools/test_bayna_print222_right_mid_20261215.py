"""Printed p. 222 PDF p. 227: independently verified thirst headwords."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)
def data(f):return json.loads((D/f).read_text())
class Print222MidTest(unittest.TestCase):
    def test_exact_printed_passages_and_original_id(self):
        chunk='entries_bayna_print222_right_mid_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(222,227,'right'))
        verb,adj=obj['entries']
        self.assertEqual([(x['arabic'],x['id']) for x in obj['entries']],[
            (n('ظَمِئَ'),'bayna_print222_20261215_311'),
            (n('ظَمْآنُ'),'bayna_print222_20261215_312')])
        self.assertEqual(verb['examples_ar'][1],n('وَأَنَّكَ لَا تَظْمَأُ فِيهَا وَلَا تَضْحَى'))
        self.assertEqual(adj['examples_ar'][1],n('كَسَرَابٍ بِقِيعَةٍ يَحْسَبُهُ الظَّمْآنُ مَاءً'))
        noun=next(x for x in data('entries_bayna_textbook_v3u14_20261207.json')['entries'] if x['id']=='bayna_textbook_v3u14_052')
        self.assertEqual(noun['source_provenance']['quran_reference'],'9:120')
        self.assertEqual(noun['examples_ar'][1],n('ذَلِكَ بِأَنَّهُمْ لَا يُصِيبُهُمْ ظَمَأٌ وَلَا نَصَبٌ'))
