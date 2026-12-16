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
