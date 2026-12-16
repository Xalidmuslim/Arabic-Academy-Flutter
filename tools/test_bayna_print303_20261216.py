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
