import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / 'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']

class Print369RightHead(unittest.TestCase):
    def test_age_and_escape_are_new_headwords_correctly_distinguished(self):
        age,escape,_=rows('entries_bayna_print369_right_head_20261217.json')
        self.assertEqual([x['arabic'] for x in (age,escape)],['هَرِمَ','هُرُوبٌ'])
        self.assertEqual(age['source_provenance']['printed_page'],369)
        self.assertIn('هَرَمًا',age['grammar'][0])
        self.assertIn('هَرَبَ',escape['grammar'][0])

    def test_trot_preserves_id_and_growl_preserves_printed_passive(self):
        trot=next(x for x in rows('entries_verbs_nature_20261025.json') if x['id']=='editorial_verbs_nature_20261025_005')
        self.assertEqual(trot['source_provenance']['pdf_page'],372)
        self.assertEqual(trot['examples_ar'][0],normalize('NFC','رَأَيْتُ الرَّجُلَ يُهَرْوِلُ لِيُدْرِكَ الْقِطَارَ.'))
        self.assertEqual(trot['example_evidence'],['printed_source_example','editorial_example_i3rab_reviewed'])
        growl=rows('entries_bayna_print369_right_head_20261217.json')[-1]
        self.assertIn('فَسُمِعَ هَرِيرُهُ',growl['examples_ar'][0])
        self.assertIn('نَائِبُ فَاعِلٍ',growl['usage_note_ar'])
