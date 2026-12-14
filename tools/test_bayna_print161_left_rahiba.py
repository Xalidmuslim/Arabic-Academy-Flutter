import json
from pathlib import Path
import unittest

D = Path('assets/data')


class BaynaPrint161RahibaTest(unittest.TestCase):
    def test_verb_and_plural_have_distinct_printed_evidence(self):
        es = json.loads((D / 'entries_bayna_print161_left_rahiba_20261214.json').read_text())['entries']
        a, b = es
        self.assertEqual((a['arabic'], b['arabic']), ('رَهِبَ', 'رُهْبَانٌ'))
        self.assertEqual(a['source_provenance']['printed_masdars'], ['رُهْبًا', 'رَهَبًا', 'رَهْبَةً'])
        self.assertEqual(a['example_evidence'].count('printed_quran_excerpt'), 3)
        self.assertEqual(b['source_provenance']['cross_reference'], 'رَاهِبٌ')

    def test_fear_noun_preserves_existing_textbook_position(self):
        es = json.loads((D / 'entries_emotional_literacy_20261025.json').read_text())['entries']
        a = next(e for e in es if e['id'] == 'editorial_emotional_20261025_013')
        self.assertEqual(a['book_references'][0]['printed_glossary_position'], 32)
        self.assertEqual(a['source_provenance']['cross_reference'], 'رَهِبَ')
        self.assertEqual(a['source_provenance']['printed_page'], 161)
