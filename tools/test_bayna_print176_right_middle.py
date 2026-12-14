import json
from pathlib import Path
import unittest
from unicodedata import normalize

class BaynaPrint176RightMiddleTest(unittest.TestCase):
    def test_scanned_forms_and_quran_excerpt_boundaries(self):
        manifest = Path('assets/data/corpus_manifest.json').read_text()
        path = 'assets/data/entries_bayna_print176_right_middle_20261214.json'
        self.assertIn(path, manifest)
        payment, tree, sixth = json.loads(Path(path).read_text())['entries']
        self.assertIn(normalize('NFC', 'سَدَادُ الدَّيْنِ'), payment['collocations'])
        self.assertEqual(tree['source_provenance']['quran_reference'], '34:16')
        self.assertEqual(tree['examples_ar'][1], normalize('NFC', 'وَشَيْءٍ مِنْ سِدْرٍ قَلِيلٍ'))
        self.assertEqual(sixth['examples_ar'][1], normalize('NFC', 'فَإِنْ كَانَ لَهُ إِخْوَةٌ فَلِأُمِّهِ السُّدُسُ'))
        self.assertTrue(all(x['visual_verification']['pdf_page'] == 180 for x in (payment, tree, sixth)))
