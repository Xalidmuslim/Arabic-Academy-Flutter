import json
from pathlib import Path
import unittest

D = Path('assets/data')

class BaynaPrint162CloseTest(unittest.TestCase):
    def test_sport_mathematics_and_currency_keep_their_ids_and_provenance(self):
        d = {e['id']:e for e in json.loads((D/'entries.json').read_text())['entries']}
        s, m, c = [d[i] for i in ('l1u12_003', 'l1u7_017', 'l1u9_005')]
        for e in (s, m, c):
            self.assertEqual(len(e['book_references']), 1)
            self.assertEqual(e['source_provenance']['printed_page'],162)
            self.assertEqual(e['example_evidence'][0],'printed_source_example')
        self.assertIn('الْفِيزِيَاءُ', m['usage_note_ar'])
        self.assertEqual(c['source_provenance']['printed_pages'],[162,163])
    def test_irrigation_scan_does_not_assert_unambiguous_fatha(self):
        d=json.loads((D/'entries_level3_13_14.json').read_text())['entries']
        e=next(x for x in d if x['id']=='l3u14_026')
        self.assertEqual(e['source_provenance']['printed_vowel_status'],'needs_cleaner_scan')
        self.assertEqual(len(e['book_references']),2)
