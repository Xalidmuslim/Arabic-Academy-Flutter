"""Printed p. 223 left: six headings and two restored articles."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)
def data(f):return json.loads((D/f).read_text())
def row(f,k):return next(r for r in data(f)['entries'] if r['id']==k)
class Print223LeftTest(unittest.TestCase):
    def test_exact_printed_heads_quran_and_visiting_use(self):
        chunk='entries_bayna_print223_left_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(223,228,'left'))
        self.assertEqual([(x['id'],x['arabic']) for x in obj['entries']],[
            ('bayna_print223_20261215_317',n('عَاتِقٌ')),
            ('bayna_print223_20261215_318',n('عَاثَ')),
        ])
        for f,k in [('entries_verbs_social_20261025.json','editorial_verbs_social_20261025_015'),
                    ('entries_bayna_textbook_v3u10_20261210.json','bayna_textbook_v3u10_036'),
                    ('entries_bayna_textbook_v2u03_20261210.json','bayna_textbook_v2u03_041')]:
            e=row(f,k)
            self.assertTrue(e['book_references'])
            self.assertEqual(e['source_provenance']['print_column'],'left')
            self.assertEqual(e['example_evidence'][0],'printed_source_example')
        self.assertIn(n('عَادَ الْمَرِيضَ'),e['additional_meanings_ar'][1])
        self.assertIn(n('صَدِيقَهُ الْمَرِيضَ'),e['examples_ar'][1])
        self.assertEqual(e['source_provenance']['example_continuation_pdf_page'],229)
        self.assertEqual(e['examples_ar'][2],n('وَالْقَمَرَ قَدَّرْنَاهُ مَنَازِلَ حَتَّى عَادَ كَالْعُرْجُونِ الْقَدِيمِ'))
        urgent=row('entries_adjectives_context_20261025.json','ind_adjective_context_20261025_008')
        self.assertEqual(urgent['examples_ar'][1],n('إِنَّ هَؤُلَاءِ يُحِبُّونَ الْعَاجِلَةَ وَيَذَرُونَ وَرَاءَهُمْ يَوْمًا ثَقِيلًا'))
        self.assertEqual(urgent['source_provenance']['quran_reference'],'76:27')
