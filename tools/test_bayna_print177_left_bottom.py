import json
from pathlib import Path
import unittest
from unicodedata import normalize

class BaynaPrint177LeftBottom(unittest.TestCase):
    def test_quote_boundaries_and_original_roof_ids(self):
        def read(name):
            return json.loads((Path('assets/data')/name).read_text())['entries']
        attack, write, shine, pail, roofs = read('entries_bayna_print177_left_bottom_20261214.json')
        self.assertEqual(attack['examples_ar'][1], normalize('NFC','يَكَادُونَ يَسْطُونَ بِالَّذِينَ يَتْلُونَ عَلَيْهِمْ آيَاتِنَا'))
        self.assertEqual(write['examples_ar'][1], normalize('NFC','ن وَالْقَلَمِ وَمَا يَسْطُرُونَ'))
        self.assertEqual(roofs['source_provenance']['cross_reference'], 'سَطْحٌ')
        roof = next(x for x in read('entries_bayna_textbook_v3u11_20261210.json') if x['id']=='bayna_textbook_v3u11_028')
        self.assertEqual([x['printed_glossary_position'] for x in roof['book_references']], [28,31])
        self.assertEqual(roof['source_provenance']['printed_page'], 177)
        line = next(x for x in read('entries_nouns_education_20261025.json') if x['id']=='ind_noun_education_20261025_043')
        self.assertEqual(line['source_provenance']['printed_headword'], 'سَطْرٌ')
        self.assertTrue(all(not x['book_references'] for x in (attack, write, shine, pail, roofs)))
