"""Printed p. 227, middle of the right column."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
def n(x):
    return unicodedata.normalize("NFC",x)
def data(f):
    return json.loads((D/f).read_text())
class Print227MiddleTest(unittest.TestCase):
    def test_exact_print_and_existing_card_id(self):
        chunk='entries_bayna_print227_right_middle_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(227,232,'right'))
        a,b=obj['entries']
        self.assertEqual([x['arabic'] for x in (a,b)],list(map(n,['عَبْرَةٌ','عَبَسَ'])))
        self.assertIn(n('عِبْرَةٌ'),a['usage_note_ar'])
        self.assertEqual(b['source_provenance']['quran_reference'],'80:1')
        self.assertEqual(b['examples_ar'][1],n('عَبَسَ وَتَوَلَّى'))
        old=next(x for x in data('entries_bayna_textbook_v4u04_20261211.json')['entries'] if x['id']=='bayna_textbook_v4u04_029')
        self.assertEqual(old['source_provenance']['printed_page'],227)
        self.assertEqual(old['examples_ar'][0],n('جَاءَتْنِي رِسَالَةٌ عَبْرَ الْبَرِيدِ الْإِلِكْتُرُونِيِّ.'))
