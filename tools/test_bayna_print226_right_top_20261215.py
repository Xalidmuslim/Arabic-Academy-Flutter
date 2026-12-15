"""Printed p. 226, right column: swimming, people, and two senses of عامل."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
def n(x):
    return unicodedata.normalize('NFC',x)
def data(f):
    return json.loads((D/f).read_text())
def row(f,k):
    return next(r for r in data(f)['entries'] if r['id']==k)
class Print226TopTest(unittest.TestCase):
    def test_exact_print_and_existing_card_ids(self):
        chunk='entries_bayna_print226_right_top_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(226,231,'right'))
        self.assertEqual([x['arabic'] for x in obj['entries']],list(map(n,['عَامَ','عَامَّةٌ','عَامِرٌ'])))
        self.assertIn(n('يَعُومُ'),obj['entries'][0]['grammar'][0])
        self.assertIn(n('خَاصَّةٌ'),obj['entries'][1]['antonyms'][0])
        verb=row('entries_bayna_textbook_v4u03_20261211.json','bayna_textbook_v4u03_042')
        worker=row('entries.json','l2u06_002')
        factor=row('entries_nouns_education_20261025.json','ind_noun_education_20261025_100')
        for r in (verb,worker,factor):
            self.assertEqual(r['source_provenance']['printed_page'],226)
            self.assertEqual(r['source_provenance']['pdf_page'],231)
            self.assertEqual(r['example_evidence'][0],'printed_source_example')
        self.assertIn(n('عُمَّالٌ'),worker['grammar'][0])
        self.assertIn(n('عَوَامِلُ'),factor['grammar'][0])
        self.assertEqual(factor['source_provenance']['print_sense_number'],2)
        self.assertEqual(factor['examples_ar'][0],n('مِنْ عَوَامِلِ الِاسْتِقْرَارِ فِي الْمُجْتَمَعِ إِقَامَةُ الْعَدْلِ.'))
