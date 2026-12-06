import json
from pathlib import Path
import unicodedata
import unittest

class TestPage39(unittest.TestCase):
    def test_first_articles_and_old_id_associations(self):
        manifest=json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        new='assets/data/entries_bayna_print39_20261207.json'
        self.assertIn(new,manifest)
        rows=json.loads(Path(new).read_text())['entries']
        self.assertEqual([e['arabic'] for e in rows[:3]], ['اِبْتِعَادٌ','اِبْتِغَاءٌ','اِبْتَغَى'])
        preserve={'entries_level3_07_08.json':['l3u08_007','l3u08_029'],
                  'entries_advanced_astronomy_20261025.json':['editorial_astronomy_20261025_062']}
        for f,ids in preserve.items():
            dataset={e['id']:e for e in json.loads(Path('assets/data',f).read_text())['entries']}
            for id in ids:
                self.assertEqual(dataset[id]['source_provenance']['printed_page'],39)
                self.assertEqual(dataset[id]['source_provenance']['pdf_page'],43)
        e=dataset['editorial_astronomy_20261025_062']
        self.assertIn('one_printed_example_excluded_across_juristic_views',e['visual_verification']['unresolved'])
        self.assertEqual(e['example_evidence'].count('printed_source_example'),2)

    def test_right_column_variants_and_continuation(self):
        rows=json.loads(Path('assets/data/entries_bayna_print39_20261207.json').read_text())['entries']
        self.assertEqual([e['arabic'] for e in rows[3:5]], ['اِبْتِلَاءٌ','اِبْتَلَى'])
        tail=rows[4]
        self.assertTrue(tail['source_provenance']['continued_in_left_column'])
        self.assertEqual(tail['example_evidence'], ['printed_source_example']*3)
        e=next(e for e in json.loads(Path('assets/data/entries.json').read_text())['entries'] if e['id']=='l1u10_026')
        self.assertIn('printed_secondary_masdar_unconfirmed',e['visual_verification']['unresolved'])
        self.assertNotEqual(e['arabic'],tail['arabic'])

    def test_left_column_distinguishes_printed_variants(self):
        rows=json.loads(Path('assets/data/entries_bayna_print39_20261207.json').read_text())['entries']
        self.assertEqual(len(rows),10)
        self.assertEqual(len({e['id'] for e in rows}),10)
        b=next(e for e in rows if e['arabic']=='اِبْنُ آدَمَ')
        self.assertEqual(b['example_evidence'].count('printed_source_example'),1)
        self.assertIn('printed_hadith_variant_unconfirmed',b['visual_verification']['unresolved'])
        d={e['id']:e for e in json.loads(Path('assets/data/entries_level3_03_04.json').read_text())['entries']}
        self.assertEqual(d['l3u04_022']['source_provenance']['printed_page'],39)
        self.assertIn('printed_example_uses_form_i_not_form_viii',d['l3u04_033']['visual_verification']['unresolved'])
        self.assertEqual(d['l3u04_033']['example_evidence'].count('printed_source_example'),2)
