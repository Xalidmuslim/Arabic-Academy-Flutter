import json
import unittest
import unicodedata
from pathlib import Path


class Print185RightBottomTest(unittest.TestCase):
    def test_existing_ids_and_column_transition(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print185_right_bottom_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        def row(file, id):
            return next(e for e in json.loads((d/file).read_text())['entries'] if e['id'] == id)
        lord = row('entries_bayna_textbook_v4u11_20261211.json','bayna_textbook_v4u11_027')
        self.assertEqual(lord['book_references'][0]['printed_lesson_page'], 279)
        self.assertTrue(lord['examples_ar'][1].endswith(n('وَسَيِّدًا وَحَصُورًا')))
        self.assertEqual(lord['examples_ar'][2], n('وَقَدَّتْ قَمِيصَهُ مِنْ دُبُرٍ وَأَلْفَيَا سَيِّدَهَا لَدَى الْبَابِ'))
        direct = row(f,'bayna_print185_20261215_009')
        self.assertEqual(direct['arabic'], n('سَيَّرَ'))
        self.assertEqual(row(f,'bayna_print185_20261215_010')['source_provenance']['cross_reference'], n('سِيرَةٌ'))
        bio = row('entries_level3_03_04.json','l3u04_020')
        self.assertEqual(bio['source_provenance']['example_continuation_column'], 'left')
        self.assertEqual(bio['examples_ar'][1], n('قَالَ خُذْهَا وَلَا تَخَفْ سَنُعِيدُهَا سِيرَتَهَا الْأُولَى'))
