import json
import unittest
import unicodedata
from pathlib import Path


class Print183LeftMiddleTest(unittest.TestCase):
    def test_senses_and_distinct_source_examples_are_retained(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print183_left_middle_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        verb, arrow = json.loads((d/f).read_text())['entries']
        self.assertEqual(verb['arabic'], n('سَهُلَ'))
        self.assertEqual(len([s for s in arrow['example_evidence'] if s == 'printed_source_example']), 2)
        self.assertEqual(len(arrow['additional_meanings_ar']), 2)
        def row(file, id):
            return next(e for e in json.loads((d/file).read_text())['entries'] if e['id'] == id)
        easy = row('entries.json','demo22')
        land = row('entries_nouns_environment_20261025.json','ind_noun_environment_20261026_058')
        self.assertEqual(easy['book_references'][0]['printed_headword'], 'سَهْلَة')
        self.assertEqual(easy['examples_ar'][0], n('كَانَ الِاخْتِبَارُ سَهْلًا الْيَوْمَ.'))
        self.assertIn(n('أَرَاضِي السُّهُولِ'), land['examples_ar'][0])
        ease = row('entries_bayna_textbook_v4u16_20261212.json','bayna_textbook_v4u16_032')
        self.assertEqual(ease['source_provenance']['cross_reference'], n('سَهُلَ'))
        self.assertNotIn('printed_source_example', ease['example_evidence'])
