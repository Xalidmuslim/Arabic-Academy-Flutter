"""Printed p. 230 left: exact Qur'an scope and separate ‘spouse’ and ‘wedding’."""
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
class Print230LeftTest(unittest.TestCase):
    def test_exact_print_and_existing_card_ids(self):
        chunk='entries_bayna_print230_left_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(230,235,'left'))
        want=['عَرَجَ','عِرْسٌ','عُرْسٌ','عَرْشٌ','عَرْضٌ']
        a=obj['entries']
        self.assertEqual([x['arabic'] for x in a],list(map(n,want)))
        self.assertEqual(a[0]['source_provenance']['quran_reference'],['24:61','48:17','70:4'])
        self.assertEqual(a[0]['examples_ar'][0],n('لَيْسَ عَلَى الْأَعْمَى حَرَجٌ وَلَا عَلَى الْأَعْرَجِ حَرَجٌ وَلَا عَلَى الْمَرِيضِ حَرَجٌ'))
        self.assertEqual(a[0]['examples_ar'][1],n('تَعْرُجُ الْمَلَائِكَةُ وَالرُّوحُ إِلَيْهِ فِي يَوْمٍ كَانَ مِقْدَارُهُ خَمْسِينَ أَلْفَ سَنَةٍ'))
        self.assertEqual(a[4]['source_provenance']['quran_reference'],'3:133')
        self.assertEqual(row('entries_bayna_textbook_v1u12_20261209.json','bayna_textbook_v1u12_024')['source_provenance']['quran_reference'],'12:2')
        verb=row('entries.json','l1u12_020')
        self.assertEqual(verb['source_provenance']['printed_page'],230)
        self.assertTrue(any(n('ظَهَرَ لَهُ') in x for x in verb['additional_meanings_ar']))
