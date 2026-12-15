import json
import unicodedata
import unittest
from pathlib import Path


class Print190LeftTest(unittest.TestCase):
    def test_variant_and_physical_page_break(self):
        data = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print190_left_top_20261215.json'
        self.assertIn(f'assets/data/{f}', json.loads((data / 'corpus_manifest.json').read_text())['files'])
        legislate, nobles = json.loads((data / f).read_text())['entries']
        self.assertEqual(legislate['source_provenance']['see_also'], n('شَرَعَ'))
        self.assertEqual(nobles['source_provenance']['cross_reference'], n('شَرِيفٌ'))
        b = 'entries_bayna_print190_left_bottom_20261215.json'
        eastern, poly, partners = json.loads((data / b).read_text())['entries']
        self.assertEqual(eastern['arabic'], n('شَرْقِيٌّ'))
        self.assertEqual(poly['examples_ar'][0], n('يَا بُنَيَّ لَا تُشْرِكْ بِاللَّهِ إِنَّ الشِّرْكَ لَظُلْمٌ عَظِيمٌ'))
        self.assertEqual(partners['source_provenance']['cross_reference'], n('شَرِيكٌ'))
        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())['entries'] if e['id'] == ident)
        officer = row('entries_level2_13_14.json', 'l2u14_007')
        self.assertIn(n('شُرَطٌ'), officer['grammar'][0])
        self.assertEqual(officer['source_provenance']['printed_page'], 190)
        east = row('entries_bayna_textbook_v1u13_20261209.json', 'bayna_textbook_v1u13_016')
        self.assertEqual(east['examples_ar'][0], n('تَشْرُقُ الشَّمْسُ مِنَ الشَّرْقِ.'))
        middle = row('entries_bayna_textbook_v2u16_20261210.json', 'bayna_textbook_v2u16_032')
        self.assertEqual(middle['source_provenance']['print_column'], 'left')
        company = row('entries.json', 'l1u8_001')
        self.assertEqual(company['source_provenance']['example_continuation_pdf_page'], 195)
        self.assertEqual(company['examples_ar'][0], n('الشَّرِكَاتُ التِّجَارِيَّةُ الْكُبْرَى تَجْنِي أَرْبَاحًا كَبِيرَةً فِي كُلِّ الْعَالَمِ.'))
