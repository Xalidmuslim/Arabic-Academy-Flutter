import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read

FILE = 'entries_bayna_print303_right_top_20261216.json'


class Print303(unittest.TestCase):
    def test_right_top_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        self.assertIn(f'assets/data/{FILE}', manifest)
        group = read(FILE)
        self.assertEqual((group['printed_page'], group['pdf_page'], group['original_scan_sha256']),
                         (303, 306, SCAN))
        self.assertEqual([x['arabic'] for x in group['entries']],
                         list(map(n, 'مُتَصَوِّرٌ مُتَطَلَّبَاتٌ مُتَعَاقِبٌ'.split())))

    def test_active_participle_is_not_passive(self):
        active = card(FILE, 'bayna_print303_right_top_20261216_1150')
        passive = card('entries_bayna_textbook_v3u15_20261208.json', 'bayna_textbook_v3u15_037')
        self.assertEqual(active['arabic'], n('مُتَصَوِّرٌ'))
        self.assertEqual(passive['arabic'], n('مُتَصَوَّرٌ'))
        self.assertNotEqual(active['id'], passive['id'])
        joined = card('entries_adjectives_material_20261025.json', 'ind_adjective_material_20261025_096')
        self.assertIn(n('مُنْفَصِلٌ: فِي الِاتِّصَالِ الْمَادِّيِّ.'), joined['antonyms'])
        self.assertEqual(joined['source_provenance']['printed_page'], 303)

    def test_right_rest_inventory_and_source_boundaries(self):
        f = 'entries_bayna_print303_right_rest_20261216.json'
        self.assertIn(f'assets/data/{f}', read('corpus_manifest.json')['files'])
        group = read(f)
        self.assertEqual((group['printed_page'], group['pdf_page'], group['original_scan_sha256']),
                         (303, 306, SCAN))
        self.assertEqual([x['arabic'] for x in group['entries']],
                         list(map(n, 'مُتْعِبٌ مُتَعَطِّشٌ مُتَفَوِّقٌ'.split())))
        active = card('entries_bayna_textbook_v4u14_20261212.json', 'bayna_textbook_v4u14_026')
        passive = card('entries_adjectives_context_20261025.json', 'ind_adjective_context_20261025_143')
        self.assertNotEqual(n(active['arabic']), n(passive['arabic']))
        self.assertEqual(active['source_provenance']['quran_reference'], '4:93')
        self.assertEqual(active['example_evidence'][1], 'printed_quran_excerpt')
        self.assertTrue(active['examples_ar'][1].endswith(n('خَالِدًا')))
        transitive = card('entries_bayna_textbook_v4u01_20261210.json', 'bayna_textbook_v4u01_057')
        self.assertTrue(any(n('النَّحْوِ') in n(x) for x in transitive['additional_meanings_ar']))
        self.assertTrue(transitive['book_references'])

    def test_left_inventory_distinctions_and_verse_attribution(self):
        f = 'entries_bayna_print303_left_20261216.json'
        self.assertIn(f'assets/data/{f}', read('corpus_manifest.json')['files'])
        group = read(f)
        self.assertEqual((group['printed_page'], group['pdf_page'], group['print_column'],
                          group['original_scan_sha256']), (303, 306, 'left', SCAN))
        self.assertEqual([x['arabic'] for x in group['entries']],
                         list(map(n, 'مُتَّقِدٌ مُتْقِنٌ مُتَّكَأٌ مُتَكَلِّمٌ مُتَلَاحِقٌ'.split())))
        active = card(f, 'bayna_print303_left_20261216_1157')
        passive = card('entries_bayna_textbook_v3u02_20261210.json', 'bayna_textbook_v3u02_032')
        self.assertNotEqual(n(active['arabic']), n(passive['arabic']))
        praise = card('entries_adjectives_character_20261025.json', 'ind_adjective_character_20261025_002')
        self.assertEqual(praise['source_provenance']['quran_references'], ['59:23', '40:27'])
        self.assertEqual(praise['example_evidence'][:2], ['printed_quran_excerpt'] * 2)
        self.assertTrue(praise['examples_ar'][0].endswith(n('الْمُتَكَبِّرُ')))
        self.assertTrue(praise['examples_ar'][1].endswith(n('مُتَكَبِّرٍ')))
        self.assertTrue(praise['book_references'])
