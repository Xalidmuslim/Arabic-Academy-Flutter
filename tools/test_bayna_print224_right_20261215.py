"""Printed p. 224 right column: distinct adverb, noun, verbs and later carryover."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)
def data(f):return json.loads((D/f).read_text())
def row(f,k):return next(r for r in data(f)['entries'] if r['id']==k)
class Print224RightTest(unittest.TestCase):
    def test_exact_printed_passages_distinct_forms_and_cross_references(self):
        for segment,headings,start in [('right_top',['عَادَةً','عَادِلٌ','عَاذَ'],319),('right_tail',['عَارَضَ','عَارِمٌ'],322)]:
            chunk=f'entries_bayna_print224_{segment}_20261215.json'
            self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
            obj=data(chunk)
            self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(224,229,'right'))
            self.assertEqual([x['arabic'] for x in obj['entries']],list(map(n,headings)))
            self.assertEqual([x['id'] for x in obj['entries']],[f'bayna_print224_20261215_{j}' for j in range(start,start+len(headings))])
            if segment=='right_top':
                adv,just,refuge=obj['entries']
                self.assertEqual(adv['source_provenance']['cross_reference'],n('عَادَةٌ'))
                self.assertEqual(just['source_provenance']['cross_reference'],n('عَدَلَ'))
                self.assertEqual(refuge['examples_ar'][1],n('قُلْ أَعُوذُ بِرَبِّ النَّاسِ'))
            else:
                _,flood=obj['entries']
                self.assertEqual(flood['source_provenance']['print_example_continuation_column'],'left')
        habit=row('entries_level2_11_12.json','l2u12_013')
        self.assertEqual(habit['arabic'],n('عَادَةٌ'))
        enemy=row('entries_bayna_textbook_v4u09_20261211.json','bayna_textbook_v4u09_033')
        self.assertEqual(enemy['examples_ar'][0],n('عَسَى اللَّهُ أَنْ يَجْعَلَ بَيْنَكُمْ وَبَيْنَ الَّذِينَ عَادَيْتُمْ مِنْهُمْ مَوَدَّةً وَاللَّهُ قَدِيرٌ وَاللَّهُ غَفُورٌ رَحِيمٌ'))
        bare=row('entries_bayna_textbook_v3u16_20261208.json','bayna_textbook_v3u16_040')
        self.assertIn(n('عَارِيًا'),bare['examples_ar'][0])
