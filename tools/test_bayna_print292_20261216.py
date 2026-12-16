import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
R = 'entries_bayna_print292_right_20261216.json'
L = 'entries_bayna_print292_left_20261216.json'

def read(path):
    return json.loads((DATA / path).read_text())

def card(path, ident):
    obj = read(path)
    return next(x for x in (obj if isinstance(obj, list) else obj['entries']) if x['id'] == ident)

def n(text):
    return unicodedata.normalize("NFC", text)

SCAN = 'af6729510f9a1c6076952542909a38859f87a8577cb6171b0b9c17e54c6d94f6'

class Print292(unittest.TestCase):
    def test_inventory_and_scan_identity(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'لَدَغَ لَدُنْ لَدُودٌ لَزِجٌ لَزِقَ لَزِمَ لِصٌّ لَصِقَ'),
                                 (L, 'left', 'لَطَّخَ لَطَمَ لَعِبٌ لُعْبَةٌ لَعِقَ')):
            self.assertIn(f'assets/data/{f}', manifest)
            obj = read(f)
            self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column']), (292, 296, column))
            self.assertEqual(obj['original_scan_sha256'], SCAN)
            self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, words.split())))
            self.assertTrue(all(x['source_provenance']['scan_sha256'] == SCAN for x in obj['entries']))
    def test_variants_and_references(self):
        for ident, f, lemma, q in [
            ('l2u07_001','entries_level2_07_08.json','لِسَانٌ','26:195'),
            ('semantic_polysemy_20261025_006','entries_semantic_disambiguation_20261025.json','لِسَانٌ','26:195'),
            ('l1u3_045','entries.json','لَدَى','73:12'),
            ('bayna_textbook_v2u02_048','entries_bayna_textbook_v2u02_20261209.json','لَعِبَ','9:65'),
        ]:
            x = card(f, ident)
            self.assertEqual(n(x['arabic']), n(lemma))
            self.assertEqual(x['source_provenance']['scan_sha256'], SCAN)
            self.assertEqual(x['source_provenance']['quran_reference'], q)
        self.assertIn(n('لُصُوقًا'), card(R,'bayna_print292_right_20261216_1061')['grammar'][0])
        self.assertEqual(card(L,'bayna_print292_left_20261216_1066')['example_evidence'][1], 'printed_hadith_excerpt')
