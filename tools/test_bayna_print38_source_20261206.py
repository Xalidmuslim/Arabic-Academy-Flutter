import json
from pathlib import Path
import unicodedata
import unittest

class TestPage38(unittest.TestCase):
    def test_new_heads_and_no_repeated_continuation(self):
        manifest = json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        new = 'assets/data/entries_bayna_print38_20261206.json'
        self.assertIn(new, manifest)
        rows = json.loads(Path(new).read_text())['entries']
        self.assertEqual(
            [unicodedata.normalize('NFC', s) for s in ('إِيَّا', 'آيَاتٌ', 'أَيَادٍ', 'أَيَّامٌ')],
            [e['arabic'] for e in rows[:4]],
        )
        self.assertEqual(len({e['id'] for e in rows}), len(rows))
        for row in rows[:4]:
            self.assertEqual((row['source_provenance']['printed_page'], row['source_provenance']['pdf_page']), (38, 42))
        self.assertIn('نَسْتَعِينُ', rows[0]['examples_ar'][0])
        self.assertEqual(rows[1]['source_provenance']['cross_reference'], 'آيَةٌ')
        self.assertEqual(rows[2]['source_provenance']['cross_reference'], 'يَدٌ')
        self.assertEqual(rows[3]['source_provenance']['cross_reference'], 'يَوْمٌ')
        self.assertNotIn('أَيٌّ', [row['arabic'] for row in rows])

    def test_right_column_completed_without_reassigning_legacy_ids(self):
        rows = json.loads(Path('assets/data/entries_bayna_print38_20261206.json').read_text())['entries']
        self.assertEqual(len(rows[:9]), 9)
        self.assertEqual(len({r['id'] for r in rows}), len(rows))
        self.assertEqual(len({r['arabic'] for r in rows}), len(rows))
        legacy = json.loads(Path('assets/data/entries.json').read_text())['entries']
        vol3 = json.loads(Path('assets/data/entries_level3_09_10.json').read_text())['entries']
        d = {e['id']: e for e in legacy + vol3}
        for id, word in [('l1u12_016', 'آيَةٌ'), ('l2u04_031', 'إِيجَارٌ'), ('l3u10_022', 'إِيذَاءٌ')]:
            self.assertEqual(d[id]['arabic'], word)
            self.assertEqual(d[id]['source_provenance']['printed_page'], 38)
            self.assertTrue(d[id]['book_references'])
            self.assertNotIn(word, [e['arabic'] for e in rows])
        self.assertIn(unicodedata.normalize('NFC', 'وَلِنَجْعَلَكَ آيَةً لِلنَّاسِ'), d['l1u12_016']['examples_ar'][2])
        self.assertEqual(d['l1u12_016']['example_evidence'].count('printed_source_example'), 4)
        self.assertEqual(d['l3u10_022']['source_provenance']['cross_reference'], 'آذَى')
        self.assertEqual(sum(r['arabic'] == 'أَيْدٍ' for r in rows), 1)
