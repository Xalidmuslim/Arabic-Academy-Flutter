"""Printed p. 221 left: victory, nails, shade, continuation and darkness."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)
def data(f): return json.loads((D/f).read_text())
def row(f,k):return next(r for r in data(f)['entries'] if r['id']==k)
class Print221LeftTest(unittest.TestCase):
    def test_exact_printed_heads_variants_and_quran(self):
        chunk='entries_bayna_print221_left_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(221,225,'left'))
        nail,plural=obj['entries']
        self.assertEqual((nail['id'],nail['arabic']),('bayna_print221_20261215_307',n('ظُفْرٌ')))
        self.assertEqual(nail['examples_ar'][2],n('وَعَلَى الَّذِينَ هَادُوا حَرَّمْنَا كُلَّ ذِي ظُفُرٍ'))
        self.assertEqual(plural['source_provenance']['cross_reference'],n('ظِلٌّ'))
        shade=row('entries_nouns_environment_20261025.json','ind_noun_environment_20261026_030')
        self.assertEqual(shade['examples_ar'][1],n('فَسَقَى لَهُمَا ثُمَّ تَوَلَّى إِلَى الظِّلِّ'))
        stay=row('entries_bayna_textbook_v2u01_20261209.json','bayna_textbook_v2u01_038')
        self.assertEqual(stay['examples_ar'][1],n('قَالُوا نَعْبُدُ أَصْنَامًا فَنَظَلُّ لَهَا عَاكِفِينَ'))
        self.assertIn('masdar',str(stay['source_provenance']))
        self.assertIn(n('ظُلُولٌ'),stay['grammar'][1])
        self.assertIn(n('نُورٌ'),row('entries_bayna_textbook_v3u11_20261210.json','bayna_textbook_v3u11_037')['antonyms'])
