import json
import unicodedata
import unittest
from pathlib import Path


class Print193RightBottomTest(unittest.TestCase):
    def test_plurals_and_printed_readings(self):
        data = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print193_right_bottom_20261215.json'
        files = json.loads((data / 'corpus_manifest.json').read_text())['files']
        self.assertTrue(f'assets/data/{f}' in files)
        apartments, distress, cracks, brother = json.loads((data / f).read_text())['entries']
        self.assertEqual([x['arabic'] for x in (apartments, distress, cracks, brother)],
                         list(map(n, ['شُقَقٌ', 'شِقْوَةٌ', 'شُقُوقٌ', 'شَقِيقٌ'])))
        self.assertEqual(apartments['source_provenance']['cross_reference'], n('شَقَّةٌ'))
        self.assertEqual(cracks['source_provenance']['cross_reference'], n('شَقٌّ'))
        self.assertEqual(distress['examples_ar'][0],
                         n('قَالُوا رَبَّنَا غَلَبَتْ عَلَيْنَا شِقْوَتُنَا وَكُنَّا قَوْمًا ضَالِّينَ'))
        self.assertIn(n('أَشِقَّاءُ'), brother['grammar'][0])

        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())['entries'] if e['id'] == ident)

        apartment = row('entries.json', 'l1u3_005')
        unhappy = row('entries_bayna_textbook_v2u14_20261210.json', 'bayna_textbook_v2u14_033')
        self.assertIn(n('الشُّقَقُ السَّكَنِيَّةُ'), apartment['examples_ar'][0])
        self.assertEqual(unhappy['examples_ar'][0:2],
                         list(map(n, ['وَلَمْ أَكُنْ بِدُعَائِكَ رَبِّ شَقِيًّا', 'فَمِنْهُمْ شَقِيٌّ وَسَعِيدٌ'])))
