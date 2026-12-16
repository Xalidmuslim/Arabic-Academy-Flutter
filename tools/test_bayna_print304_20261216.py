import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read

FILE = 'entries_bayna_print304_right_top_20261216.json'


class Print304(unittest.TestCase):
    def test_right_top_inventory(self):
        self.assertIn(f'assets/data/{FILE}', read('corpus_manifest.json')['files'])
        group = read(FILE)
        self.assertEqual((group['printed_page'], group['pdf_page'], group['original_scan_sha256']),
                         (304, 307, SCAN))
        self.assertEqual([x['arabic'] for x in group['entries']],
                         list(map(n, 'مُتَلَاصِقٌ مُتَمِّمٌ مَتَّنَ'.split())))
        verb = group['entries'][-1]
        self.assertIn(n('يُمَتِّنُ'), verb['grammar'][0])
        self.assertTrue(all(x == 'printed_source_example' for x in verb['example_evidence']))
        term = card('entries_bayna_textbook_v4u13_20261212.json', 'bayna_textbook_v4u13_033')
        self.assertEqual(term['source_provenance']['printed_page'], 304)
        self.assertTrue(term['book_references'])
        self.assertTrue(all('قَرَوِيّ' not in x for x in term['antonyms']))

    def test_right_rest_inventory(self):
        f = 'entries_bayna_print304_right_rest_20261216.json'
        self.assertIn(f'assets/data/{f}', read('corpus_manifest.json')['files'])
        group = read(f)
        self.assertEqual((group['printed_page'], group['pdf_page'], group['original_scan_sha256']),
                         (304, 307, SCAN))
        self.assertEqual([x['arabic'] for x in group['entries']],
                         list(map(n, 'مُتَنَاهٍ مُتَهَاوِنٌ مُتَوَاتِرٌ'.split())))
        self.assertEqual(group['entries'][0]['source_provenance']['printed_heading_forms'],
                         list(map(n, 'مُتَنَاهٍ الْمُتَنَاهِي'.split())))
        for chunk, ident in [('entries_advanced_expression_20261025.json', 'editorial_expression_20261025_012'),
                             ('entries_level3_03_04.json', 'l3u04_004')]:
            entry = card(chunk, ident)
            self.assertEqual(entry['source_provenance']['printed_page'], 304)
            self.assertEqual(entry['arabic'], n('مَتْنٌ'))
            self.assertEqual(entry['antonyms'], [])
        technical = group['entries'][-1]
        self.assertIn(n('تَوَاطُؤَهُمْ'), technical['meaning_ar'])
        self.assertIn(n('مَحْسُوسٍ'), technical['meaning_ar'])

    def test_left_vocalization_id_and_source_boundaries(self):
        for f, words in [
            ('entries_bayna_print304_left_top_20261216.json', 'مُتَوَاصِلٌ'),
            ('entries_bayna_print304_left_rest_20261216.json', 'مُثَقَّفٌ مُثْقَلٌ مَثَلَ'),
        ]:
            self.assertIn(f'assets/data/{f}', read('corpus_manifest.json')['files'])
            d = read(f)
            self.assertEqual((d['printed_page'], d['pdf_page'], d['print_column']), (304, 307, 'left'))
            self.assertEqual([x['arabic'] for x in d['entries']], list(map(n, words.split())))
        for f, ident in [('entries_practical_textiles_20261025.json', 'editorial_textiles_20261025_083'),
                         ('entries_adjectives_material_20261025.json', 'ind_adjective_material_20261025_017')]:
            e = card(f, ident)
            self.assertEqual(e['arabic'], n('مَتِينٌ'))
            self.assertFalse(any('مُتِين' in x for x in e['examples_ar'] + e['collocations']))
            self.assertEqual(e['example_evidence'][0], 'printed_quran_full_verse')
            self.assertEqual(e['source_provenance']['quran_reference'], '51:58')
        proverb = card('entries_level3_11_12.json', 'l3u11_001')
        self.assertEqual(proverb['source_provenance']['continued_on'], {'printed_page': 305, 'pdf_page': 308})
        self.assertEqual(proverb['example_evidence'][1], 'printed_quran_excerpt')
