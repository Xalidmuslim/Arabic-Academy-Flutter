"""Printed p. 219 left tail: two Quran quotation boundaries and p. 220 carryover."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)
def data(f):
    return json.loads((D/f).read_text())

class Print219LeftTailTest(unittest.TestCase):
    def test_exact_printed_passages_and_original_id(self):
        chunk='entries_bayna_print219_left_tail_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        adj=next(x for x in data('entries.json')['entries'] if x['id']=='l1u6_004')
        self.assertEqual(adj['arabic'],n('طَيِّبٌ'))
        self.assertEqual(adj['book_references'][0]['index'],4)
        self.assertEqual(adj['source_provenance']['quran_reference'],['5:100','24:26'])
        self.assertEqual(adj['examples_ar'][:2],list(map(n,[
            'لَا يَسْتَوِي الْخَبِيثُ وَالطَّيِّبُ وَلَوْ أَعْجَبَكَ كَثْرَةُ الْخَبِيثِ',
            'وَالْخَبِيثُونَ لِلْخَبِيثَاتِ وَالطَّيِّبَاتُ لِلطَّيِّبِينَ وَالطَّيِّبُونَ لِلطَّيِّبَاتِ',
        ])))
        self.assertIn(n('خَبِيثٌ'),adj['antonyms'])
        v,=data(chunk)['entries']
        self.assertEqual(v['id'],'bayna_print219_20261215_297')
        self.assertEqual(v['arabic'],n('طَيَّبَ'))
        self.assertEqual(v['source_provenance']['example_continuation_pdf_page'],224)
        self.assertIn(n('قَبْلَ خُرُوجِهِ'),v['examples_ar'][1])
        self.assertIn(n('لَيْسَ لَفْظَ الْحَدِيثِ'),v['usage_note_ar'])
