"""Printed p. 221: ظاء starts with four independent entries, after the chart."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)
class Print221TopTest(unittest.TestCase):
    def test_exact_printed_heads_and_quran_witnesses(self):
        chunk='entries_bayna_print221_right_top_20261215.json'
        self.assertIn(f'assets/data/{chunk}',json.loads((D/'corpus_manifest.json').read_text())['files'])
        obj=json.loads((D/chunk).read_text())
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(221,225,'right'))
        rows=obj['entries']
        self.assertEqual([x['arabic'] for x in rows],list(map(n,['ظَالِمٌ','ظَاهِرٌ','ظَاهِرَةٌ','ظَبْيٌ'])))
        self.assertEqual([x['id'] for x in rows],[f'bayna_print221_20261215_{x}' for x in range(300,304)])
        self.assertEqual(rows[0]['examples_ar'][0],n('وَمَا ظَلَمْنَاهُمْ وَلَكِنْ كَانُوا هُمُ الظَّالِمِينَ'))
        self.assertEqual(rows[1]['examples_ar'][1],n('وَذَرُوا ظَاهِرَ الْإِثْمِ وَبَاطِنَهُ'))
        self.assertEqual(rows[2]['antonyms'],[])
        self.assertIn(n('ظِبَاءٌ'),rows[3]['grammar'][0])
