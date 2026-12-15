import json
import unittest
import unicodedata
from pathlib import Path


class Print185RightMiddleTest(unittest.TestCase):
    def test_existing_ids_and_printed_examples(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print185_right_middle_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        def row(file, id):
            return next(e for e in json.loads((d/file).read_text())['entries'] if e['id'] == id)
        car = row('entries.json', 'l1u4_003')
        self.assertEqual(car['book_references'][0]['printed_glossary_position'], 17)
        self.assertEqual(car['examples_ar'][0], n('تَمْتَلِئُ شَوَارِعُ الْمُدُنِ بِالسَّيَّارَاتِ، فَتَزْدَحِمُ الشَّوَارِعُ.'))
        self.assertIn(n('قَافِلَةٌ'), car['additional_meanings_ar'][0])
        policy = row('entries_semantic_disambiguation_20261025.json', 'semantic_polysemy_20261025_060')
        self.assertEqual(policy['book_references'][0]['printed_glossary_position'], 30)
        self.assertIn(n('بَقِيَّةِ الدُّوَلِ'), policy['examples_ar'][0])
        political = row('entries_bayna_textbook_v4u09_20261211.json', 'bayna_textbook_v4u09_030')
        self.assertEqual(political['book_references'][0]['printed_glossary_page'], 434)
        self.assertEqual(political['examples_ar'][1], n('وَزِيرُ الْخَارِجِيَّةِ سِيَاسِيٌّ مِنَ الدَّرَجَةِ الْأُولَى.'))
        whips = row(f, 'bayna_print185_20261215_007')
        self.assertEqual(whips['source_provenance']['cross_reference'], n('سَوْطٌ'))
        self.assertEqual(whips['source_provenance']['printed_page'], 185)
