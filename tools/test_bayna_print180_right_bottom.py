import json
import unittest
from pathlib import Path
class Print180RightBottomTest(unittest.TestCase):
    def test_existing_ids_and_distinct_print_senses(self):
        data = Path('assets/data')
        name = 'entries_bayna_print180_right_bottom_20261214.json'
        self.assertIn(name, (data/'corpus_manifest.json').read_text())
        rows = json.loads((data/name).read_text())['entries']
        self.assertEqual(rows[0]['source_provenance']['cross_reference'], 'سُلْطَانٌ')
        def row(f,id):
            return next(x for x in json.loads((data/f).read_text())['entries'] if x['id']==id)
        p = row('entries_level4_draft_15_16.json','l4u16_022')
        self.assertEqual(p['source_provenance']['quran_reference'],'59:23')
        self.assertEqual(p['example_evidence'][0],'printed_quran_excerpt')
        self.assertEqual(p['book_references'][0]['index'],22)
        p = row('entries_level2_13_14.json','l2u14_002')
        self.assertEqual(p['book_references'][1]['printed_glossary_position'],29)
        self.assertEqual(p['source_provenance']['printed_page'],180)
