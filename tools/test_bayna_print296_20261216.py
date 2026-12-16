import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print296_right_20261216.json'
L = 'entries_bayna_print296_left_20261216.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize("NFC", text)

SCAN = 'a2d98cbf6cd309bac2ac072e09679260b1fa20dec0af4cfa7ddf82d7fae2f995'

class Print296(unittest.TestCase):
    def test_inventory_and_existing_ids(self):
        manifest = read('corpus_manifest.json')['files']
        self.assertIn(f'assets/data/{R}', manifest)
        obj = read(R)
        self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (296, 299, 'right'))
        self.assertEqual(obj['original_scan_sha256'], SCAN)
        self.assertEqual([x['arabic'] for x in obj['entries']], [n('لَيْمُونٌ')])
        ids = [('entries.json','l1u6_001','لَيْلٌ'),
               ('entries_bayna_textbook_v1u11_20261209.json','bayna_textbook_v1u11_032','لَيْسَ'),
               ('entries_practical_textiles_20261025.json','editorial_textiles_20261025_082','لَيِّنٌ'),
               ('entries_adjectives_material_20261025.json','ind_adjective_material_20261025_002','لَيِّنٌ')]
        for f, ident, h in ids:
            x = card(f, ident)
            self.assertEqual(x['arabic'], n(h))
            self.assertEqual(x['source_provenance']['printed_page'], 296)
    def test_quran_boundaries(self):
        night = card('entries.json','l1u6_001')
        self.assertEqual(night['source_provenance']['quran_references'], ['2:51','89:1','89:2'])
        self.assertEqual(night['example_evidence'][4], 'printed_quran_full_verse_pair')
