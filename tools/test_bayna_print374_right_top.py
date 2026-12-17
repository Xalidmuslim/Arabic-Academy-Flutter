import json
import unittest
from pathlib import Path
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / 'assets/data'

def find(file, lemma):
    return next(row for row in json.loads((D / file).read_bytes())['entries'] if row['arabic'] == lemma)

class Print374RightTop(unittest.TestCase):
    def test_printed_evidence_and_stable_ids(self):
        rows = [
            (find('entries_bayna_textbook_v2u09_20261210.json', 'وَاسِعٌ'), 'bayna_textbook_v2u09_068'),
            (find('entries_bayna_print374_right_top_20261217.json', 'وَاسَى'), 'bayna_print374_right_top_20261217_1890'),
            (find('entries_verbs_social_20261025.json', 'وَاصَلَ'), 'editorial_verbs_social_20261025_102'),
        ]
        for row, identity in rows:
            self.assertEqual(row['id'], identity)
            p = row['source_provenance']
            self.assertEqual((p['printed_page'], p['pdf_page'], p['print_column']), (374, 377, 'right'))
            self.assertEqual(len(row['examples_ar']), len(row['example_evidence']))
        vast, console, resume = [row for row, _ in rows]
        self.assertEqual(vast['examples_ar'][0], normalize('NFC', 'إِنَّ اللَّهَ وَاسِعٌ عَلِيمٌ'))
        self.assertEqual(vast['source_provenance']['quran_reference'], '2:115')
        self.assertTrue(vast['book_references'])
        self.assertEqual(console['source_provenance']['printed_masdar'], normalize('NFC', 'مُوَاسَاةٌ'))
        self.assertEqual(resume['examples_ar'][0], normalize('NFC', 'وَاصَلَ الطَّالِبُ الْقِرَاءَةَ حَتَّى الصَّبَاحِ.'))
