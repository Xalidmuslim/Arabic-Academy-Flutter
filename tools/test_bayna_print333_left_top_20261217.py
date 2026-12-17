import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"

class Print333LeftTop(unittest.TestCase):
    def setUp(self):
        self.rows = {e['arabic']: e for e in json.loads((D / 'entries_bayna_print333_left_top_20261217.json').read_text())['entries']}

    def test_scoped_print_evidence_and_no_fake_textbook_links(self):
        self.assertEqual(list(self.rows), [u.normalize('NFC', s) for s in ['مَكْتُومٌ','مَكَثَ','مُكَثَّفٌ','مُكَدَّسَةٌ']])
        for e in self.rows.values():
            self.assertEqual((e['source_provenance']['printed_page'], e['source_provenance']['pdf_page'], e['source_provenance']['print_column']), (333, 336, 'left'))
            self.assertEqual(e['book_references'], [])

    def test_makatha_vocalization_and_quran_excerpt(self):
        e = self.rows['مَكَثَ']
        self.assertEqual(e['source_provenance']['quran_reference'], '13:17')
        self.assertEqual(e['examples_ar'][1], u.normalize('NFC', 'وَأَمَّا مَا يَنْفَعُ النَّاسَ فَيَمْكُثُ فِي الْأَرْضِ'))
        self.assertEqual(e['example_evidence'][1], 'printed_quran_excerpt')
        self.assertIn('مُكْثًا وَمُكُوثًا',e['grammar'][0])
