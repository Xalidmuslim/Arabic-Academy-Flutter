import json
from pathlib import Path
import unittest
from unicodedata import normalize

class BaynaPrint177LeftTop(unittest.TestCase):
    def test_exact_print_and_existing_textbook_reference(self):
        def read(name):
            return json.loads((Path('assets/data')/name).read_text())['entries']
        secret, fast = read('entries_bayna_print177_left_top_20261214.json')
        self.assertEqual(secret['examples_ar'][1], normalize('NFC','يَوْمَ تُبْلَى السَّرَائِرُ'))
        self.assertEqual(fast['examples_ar'][0], normalize('NFC','الْحِصَانُ سَرِيعٌ لَكِنَّ الْقِطَارَ أَسْرَعُ.'))
        bed = next(x for x in read('entries.json') if x['id']=='l1u3_013')
        self.assertEqual(bed['examples_ar'][1], normalize('NFC','فِيهَا سُرُرٌ مَرْفُوعَةٌ'))
        self.assertEqual(bed['book_references'][0]['printed_glossary_position'], 30)
        self.assertTrue(any(x['id']=='l3u07_027' for x in read('entries_level3_07_08.json')))
