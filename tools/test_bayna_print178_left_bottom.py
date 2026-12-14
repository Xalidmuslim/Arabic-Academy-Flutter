import json
from pathlib import Path
import unittest
from unicodedata import normalize

class BaynaPrint178LeftBottom(unittest.TestCase):
    def test_exact_excerpts_and_plural_crossreferences(self):
        p=Path('assets/data/entries_bayna_print178_left_bottom_20261214.json')
        e=json.loads(p.read_text())['entries']
        self.assertEqual([x['arabic'] for x in e],[normalize('NFC',x) for x in ('سَفَكَ','سُفُنٌ','سَفِهَ','سُفَهَاءُ','سُفُوحٌ')])
        self.assertEqual(e[0]['source_provenance']['quran_reference'],'2:30')
        self.assertTrue(e[0]['examples_ar'][0].endswith(normalize('NFC','وَيَسْفِكُ الدِّمَاءَ')))
        self.assertEqual(e[2]['source_provenance']['quran_reference'],'2:130')
        self.assertEqual(e[2]['examples_ar'][1],normalize('NFC','وَمَنْ يَرْغَبُ عَنْ مِلَّةِ إِبْرَاهِيمَ إِلَّا مَنْ سَفِهَ نَفْسَهُ'))
        self.assertIn(normalize('NFC','الْفَرَّاءُ'),e[2]['usage_note_ar'])
        self.assertIn(normalize('NFC','الزَّجَّاجُ'),e[2]['usage_note_ar'])
        self.assertEqual([e[i]['source_provenance']['cross_reference'] for i in [1,3,4]],['سَفِينَةٌ','سَفِيهٌ','سَفْحٌ'])
