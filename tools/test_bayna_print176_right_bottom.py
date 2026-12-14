import json
from pathlib import Path
import unittest
from unicodedata import normalize

class BaynaPrint176RightBottomTest(unittest.TestCase):
    def test_crossrefs_and_exact_quran_boundaries(self):
        path = 'assets/data/entries_bayna_print176_right_bottom_20261214.json'
        self.assertIn(path, Path('assets/data/corpus_manifest.json').read_text())
        guard, dams, idle, sound = json.loads(Path(path).read_text())['entries']
        self.assertEqual(guard['source_provenance']['cross_reference'], 'سَادِنٌ')
        self.assertEqual(dams['source_provenance']['cross_reference'], normalize('NFC', 'سَدٌّ'))
        self.assertEqual(dams['book_references'], [])
        self.assertEqual(idle['examples_ar'][1], normalize('NFC', 'أَيَحْسَبُ الْإِنْسَانُ أَنْ يُتْرَكَ سُدًى'))
        self.assertEqual(sound['examples_ar'][1], normalize('NFC', 'فَلْيَتَّقُوا اللَّهَ وَلْيَقُولُوا قَوْلًا سَدِيدًا'))
