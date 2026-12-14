import json
from pathlib import Path
import unittest
from unicodedata import normalize

class BaynaPrint177RightMiddle(unittest.TestCase):
    def test_exact_print_and_existing_links(self):
        def read(name):
            return json.loads((Path('assets/data') / name).read_text())['entries']
        def row(name, id):
            return next(x for x in read(name) if x['id'] == id)
        theft = row('entries_bayna_textbook_v2u14_20261210.json', 'bayna_textbook_v2u14_031')
        verb = row('entries_bayna_textbook_v3u09_20261210.json', 'bayna_textbook_v3u09_030')
        pants = row('entries_practical_textiles_20261025.json', 'editorial_textiles_20261025_034')
        saddle, = read('entries_bayna_print177_right_middle_20261214.json')
        self.assertEqual(theft['source_provenance']['cross_reference'], 'سَرَقَ')
        self.assertEqual(theft['book_references'][0]['printed_glossary_position'], 31)
        self.assertEqual(verb['book_references'][0]['printed_glossary_position'], 30)
        self.assertEqual(verb['source_provenance']['quran_reference'], '60:12')
        self.assertEqual(verb['examples_ar'][1], normalize('NFC', 'يُبَايِعْنَكَ عَلَى أَنْ لَا يُشْرِكْنَ بِاللَّهِ شَيْئًا وَلَا يَسْرِقْنَ'))
        self.assertEqual(pants['source_provenance']['printed_headword'], 'سِرْوَالٌ')
        self.assertEqual(saddle['source_provenance']['cross_reference'], 'سَرْجٌ')
