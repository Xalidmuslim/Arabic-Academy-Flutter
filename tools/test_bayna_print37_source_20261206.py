import json
from pathlib import Path
import unittest
import unicodedata

class TestPage37(unittest.TestCase):
    def test_existing_source_text_and_new_headwords(self):
        manifest = json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        new = 'assets/data/entries_bayna_print37_20261206.json'
        self.assertIn(new, manifest)
        rows = json.loads(Path(new).read_text())['entries']
        self.assertEqual([unicodedata.normalize('NFC', s) for s in (
            'أَوْفَدَ', 'أَوْقَاتٌ', 'أَوْقَدَ', 'أَوْقَفَ', 'أُوقِيَّةٌ', 'أَوْكَارٌ'
        )], [e['arabic'] for e in rows[:6]])
        for i, count in enumerate([1, 0, 2, 3, 0, 0]):
            e = rows[i]
            self.assertEqual((e['source_provenance']['printed_page'], e['source_provenance']['pdf_page']), (37, 41))
            self.assertEqual(e['example_evidence'].count('printed_source_example'), count)
            self.assertEqual(len(e['example_evidence']), len(e['examples_ar']))
        self.assertEqual(rows[1]['source_provenance']['cross_reference'], 'وَقْتٌ')
        self.assertEqual(rows[5]['source_provenance']['cross_reference'], 'وَكْرٌ')
        self.assertIn('أَطْفَأَهَا', rows[2]['examples_ar'][1])
        self.assertEqual(len(rows[3]['additional_meanings_ar']), 2)
        self.assertTrue(all('أَوْغَرَ' != e['arabic'] for e in rows))
