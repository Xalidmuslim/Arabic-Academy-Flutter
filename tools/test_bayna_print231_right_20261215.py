"""Printed p. 231 right: three different ع ر ض forms and two distinct vowel patterns under ع ر ق."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
def n(x):
    return unicodedata.normalize("NFC",x)
def data(f):
    return json.loads((D/f).read_text())
def row(f,k):
    return next(x for x in data(f)['entries'] if x['id']==k)
class Print231RightTest(unittest.TestCase):
    def test_exact_print_and_existing_card_ids(self):
        chunk='entries_bayna_print231_right_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(231,236,'right'))
        want=['عِرْضٌ','عَرَضًا','عَرِقَ']
        self.assertEqual([x['arabic'] for x in obj['entries']],list(map(n,want)))
        h=row('entries_bayna_textbook_v1u14_20261209.json','bayna_textbook_v1u14_040')
        j=row('entries.json','l1u14_008')
        for x in (h,j):
            self.assertEqual(x['source_provenance']['printed_page'],231)
            self.assertEqual(x['source_provenance']['quran_reference'],'2:198')
            self.assertEqual(x['examples_ar'][0],n('الْحَجُّ عَرَفَةُ'))
            self.assertEqual(x['examples_ar'][1],n('فَإِذَا أَفَضْتُمْ مِنْ عَرَفَاتٍ فَاذْكُرُوا اللَّهَ عِنْدَ الْمَشْعَرِ الْحَرَامِ'))
        t=row('entries_bayna_textbook_v2u01_20261209.json','bayna_textbook_v2u01_042')
        self.assertEqual(t['source_provenance']['quran_reference'],'7:46')
        self.assertEqual(t['examples_ar'][1],n('يَعْرِفُونَ كُلًّا بِسِيمَاهُمْ'))
        self.assertEqual(row('entries_bayna_textbook_v3u14_20261207.json','bayna_textbook_v3u14_053')['arabic'],n('عَرَقٌ'))
        self.assertEqual(row('entries_level3_09_10.json','l3u09_018')['arabic'],n('عِرْقٌ'))
        self.assertEqual(row('entries.json','l1u12_020')['source_provenance']['printed_page'],230)
