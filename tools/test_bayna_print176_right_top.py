import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint176RightTopTest(unittest.TestCase):
    def test_distinguishes_verb_and_noun_without_losing_textbook_id(self):
        def row(path, id):
            return next(x for x in json.loads((D / path).read_text())['entries'] if x['id'] == id)
        noun = row('entries_advanced_ecology_20261025_b.json', 'editorial_earth_20261025_b_024')
        extra = row('entries_nouns_environment_20261025.json', 'ind_noun_environment_20261026_158')
        verb = row('entries_bayna_print176_right_top_20261214.json', 'bayna_print176_20261214_001')
        self.assertEqual(noun['arabic'], extra['arabic'])
        self.assertNotEqual(noun['id'], verb['id'])
        self.assertEqual(noun['book_references'][0]['printed_glossary_position'], 30)
        self.assertEqual(noun['book_references'][0]['printed_headword'], 'سُدُود')
        self.assertEqual(noun['source_provenance']['quran_reference'], '36:9')
        self.assertEqual(noun['examples_ar'][0], normalize('NFC', 'وَجَعَلْنَا مِنْ بَيْنِ أَيْدِيهِمْ سَدًّا وَمِنْ خَلْفِهِمْ سَدًّا'))
        self.assertEqual(verb['examples_ar'][1], normalize('NFC', 'سَدَّ الْفَجْوَةَ بَيْنَ الْجِدَارَيْنِ بِالتُّرَابِ.'))
        self.assertTrue(all(x['visual_verification']['pdf_page'] == 180 for x in [noun, verb]))
