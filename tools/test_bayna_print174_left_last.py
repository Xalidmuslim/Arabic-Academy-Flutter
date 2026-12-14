import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint174LeftLastTest(unittest.TestCase):
    def test_existing_ids_and_verse_spanning_pages(self):
        def get(f, i):
            return next(e for e in json.loads((D / f).read_text())['entries'] if e['id'] == i)
        rhyme = get('entries_level4_draft_07_08.json', 'l4draft07_012')
        record = get('entries_level3_15_16.json', 'l3u16_029')
        prison = get('entries_level2_13_14.json', 'l2u14_027')
        jail = get('entries_bayna_textbook_v2u14_20261210.json', 'bayna_textbook_v2u14_030')
        self.assertIn(record['book_reference'], record['book_references'])
        self.assertIn(jail['book_reference'], jail['book_references'])
        self.assertEqual(rhyme['source_provenance']['printed_page'], 174)
        self.assertEqual(prison['source_provenance']['quran_reference'], '12:36')
        self.assertEqual(jail['source_provenance']['printed_quran_excerpt_continues_on_pdf_page'], 179)
        self.assertEqual(jail['examples_ar'][1], normalize('NFC', 'إِلَّا أَنْ يُسْجَنَ أَوْ عَذَابٌ أَلِيمٌ'))
        self.assertEqual(record['examples_ar'][1],
                         normalize('NFC', 'سُجِّلَتْ دُرُوسُ «الْعَرَبِيَّةِ بَيْنَ يَدَيْكَ» عَلَى أَشْرِطَةٍ.'))
