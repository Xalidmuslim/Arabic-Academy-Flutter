"""Printed p. 230 right, including the distinction from the previous page's carryover."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
def n(x):
    return unicodedata.normalize("NFC",x)
def data(f):
    return json.loads((D/f).read_text())
class Print230RightTest(unittest.TestCase):
    def test_exact_print_and_existing_card_ids(self):
        chunk='entries_bayna_print230_right_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(230,235,'right'))
        want=['عَذْرَاءُ','عِذْقٌ','عَذَلَ','عَرَاءٌ','عَرَائِسُ','عَرَّافٌ','عَرَاقِيبُ','عَرَبٌ','عَرُبَ','عَرَبَاتٌ','عَرْبَدَ']
        self.assertEqual([x['arabic'] for x in obj['entries']],list(map(n,want)))
        a=obj['entries']
        self.assertIn(n('أَعْذَاقٌ'),a[1]['grammar'][0])
        self.assertIn(n('عُذُوقٌ'),a[1]['grammar'][0])
        self.assertEqual(a[3]['examples_ar'][1],n('فَنَبَذْنَاهُ بِالْعَرَاءِ وَهُوَ سَقِيمٌ'))
        self.assertEqual(a[4]['source_provenance']['cross_reference'],n('عَرُوسٌ'))
        self.assertEqual(a[5]['example_evidence'][0],'printed_hadith_wording_attested')
        self.assertEqual(a[6]['source_provenance']['cross_reference'],n('عُرْقُوبٌ'))
        self.assertEqual(a[7]['source_provenance']['cross_reference'],n('عَرَبِيٌّ'))
        self.assertIn(n('يَعْرُبُ'),a[8]['grammar'][0])
        self.assertEqual(a[9]['source_provenance']['cross_reference'],n('عَرَبَةٌ'))
        cart=next(x for x in data('entries_bayna_textbook_v2u09_20261210.json')['entries'] if x['id']=='bayna_textbook_v2u09_044')
        self.assertEqual(cart['source_provenance']['printed_page'],230)
        prior=next(x for x in data('entries_bayna_print15_19_restored_20261121.json')['entries'] if x['id']=='bayna_print15_19_restored_20261121_003')
        self.assertEqual(prior['arabic'],n('أَعْذَاقٌ'))
        self.assertEqual(prior['source_provenance']['printed_page'],19)
