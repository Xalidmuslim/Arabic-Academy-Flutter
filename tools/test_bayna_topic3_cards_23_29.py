import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path("assets/data")
N=lambda s:normalize("NFC",s)
IDS=('demo28','l1u3_010','level1_topic1_028','l1u3_046','l1u3_014','l1u3_016','l1u3_020')

class HousingCards23To29(unittest.TestCase):
    def test_examples_are_sourced_and_keep_print_context(self):
        rows={r['id']:r for r in json.loads((ROOT/'entries.json').read_text())['entries']}
        for i,k in enumerate(IDS,23):
            with self.subTest(position=i):
                r=rows[k]
                ref=next(x for x in r['book_references'] if (x['book'],x['chapter'])==(1,3))
                self.assertEqual((ref['printed_glossary_position'],ref['pdf_glossary_page']),(i,257))
                self.assertEqual(len(r['examples_ar']),len(r['example_evidence']))
                self.assertTrue(all(N(x)==x for x in r['examples_ar']))
                self.assertGreaterEqual(len(r['grammar']),2)
                if i!=26:
                    self.assertIn('textbook_source_example',r['example_evidence'])
        self.assertIn(N('وَقَالَ يَا بَنِيَّ لَا تَدْخُلُوا مِنْ بَابٍ وَاحِدٍ'),rows[IDS[0]]['examples_ar'])
        self.assertIn(N('مَا رَقْمُ شَقَّتِكَ؟'),rows[IDS[2]]['examples_ar'])
        self.assertIn(N('سِتَارٌ'),' '.join(rows[IDS[4]]['synonyms']))
        self.assertIn(N('سَجَاجِيدُ'),' '.join(rows[IDS[5]]['grammar']))
        self.assertIn(N('سَخَّانَةُ الْحَمَّامِ'),' '.join(rows[IDS[6]]['synonyms']))
