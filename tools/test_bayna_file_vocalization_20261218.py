import json
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'
def find(file, key, value):
    return next(x for x in json.loads((DATA / (file + '.json')).read_text())['entries'] if x[key] == value)

class FileVocalizationTest(unittest.TestCase):
    def test_two_attested_readings_remain_separate(self):
        overlay = find('reviewed_articles_v1', 'arabic', normalize('NFC', 'مِلَفٌّ'))
        p = overlay['print_vocalization_discrepancy']
        self.assertEqual(p['status'], 'attested_print_fatha_academic_kasra_retained')
        self.assertEqual((p['printed_page'], p['pdf_page'], p['second_copy_pdf_page']), (336, 339, 340))
        self.assertIn(normalize('NFC', 'مَلَفٌّ'), ' '.join(v['ar'] for v in overlay['important']))
        for file, key in (
            ('entries_daily_education_20261025', 'editorial_daily_education_20261025_019'),
            ('entries_semantic_disambiguation_20261025', 'semantic_polysemy_20261025_054'),
            ('entries_nouns_technology_20261025', 'ind_noun_technology_20261026_045'),
        ):
            with self.subTest(key=key):
                entry = find(file, 'id', key)
                self.assertEqual(entry['arabic'], normalize('NFC', 'مِلَفٌّ'))
                self.assertIn(normalize('NFC', 'مَلَفَّاتٍ'), entry['source_provenance']['printed_example_ar'])
                self.assertIn(normalize('NFC', 'مِلَفَّاتٍ'), entry['examples_ar'][0])
                self.assertEqual(entry['visual_verification']['status'], p['status'])
                self.assertIn(normalize('NFC', 'مَعْجَمُ الْغَنِيِّ'), entry['usage_note_ar'])
        rows = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text().splitlines()
        self.assertEqual(next(s.split('\t')[2:] for s in rows if s.split('\t')[0] == overlay['arabic']), ['336/339', 'yes', 'checked_2026-12-18'])
