"""Printed p. 219 left upper: pilot, clay worker and perfume."""
import json
import unicodedata
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)
def data(f):
    return json.loads((D/f).read_text())
def row(f,key):
    return next(x for x in data(f)['entries'] if x['id']==key)

class Print219LeftUpperTest(unittest.TestCase):
    def test_confirmed_lemmas_and_existing_lesson_links(self):
        chunk='entries_bayna_print219_left_top_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(219,223,'left'))
        self.assertEqual([(x['id'],x['arabic']) for x in obj['entries']],[
            ('bayna_print219_20261215_295',n('طَيَّانٌ')),
            ('bayna_print219_20261215_296',n('طِيبٌ')),
        ])
        pilot=row('entries.json','l1u8_007')
        other=row('entries_nouns_transport_20261025.json','ind_noun_transport_20261026_099')
        self.assertEqual(pilot['arabic'],other['arabic'])
        self.assertEqual(pilot['book_references'][0]['printed_glossary_position'],16)
        self.assertEqual(pilot['source_provenance']['print_segment'],'left_top')
        self.assertIn('https://sunnah.com/bukhari:3709',pilot['sources'])
        self.assertIn(n('قَوَالِبَ الطِّينِ'),obj['entries'][0]['meaning_ar'])
        self.assertIn(n('طُيُوبٌ'),obj['entries'][1]['grammar'][0])
        for item in [*obj['entries'],pilot]:
            self.assertEqual(len(item['examples_ar']),len(item['example_evidence']))
            self.assertEqual(item['example_evidence'][0],'printed_source_example')
