import json
from pathlib import Path
import unittest
from unicodedata import normalize

DATA=Path(__file__).resolve().parents[1]/'assets/data'


class Print364LeftMiddle(unittest.TestCase):
    def test_scoped_restoration_of_three_printed_articles(self):
        f=DATA/'entries_bayna_print364_left_middle_20261217.json'
        rows=json.loads(f.read_text())['entries']
        self.assertEqual([x['arabic'] for x in rows],
                         [normalize('NFC',x) for x in ('نَوَّهَ','نَوَوِيٌّ','نَوَى')])
        self.assertTrue(all(x['source_provenance']['print_segment']=='left_middle' for x in rows))
        self.assertTrue(all(x['example_evidence']==['printed_source_example'] for x in rows))
        self.assertTrue(all(not x['book_references'] for x in rows))
        self.assertIn('يَنْوِي',rows[2]['grammar'][0])
        self.assertIn('نَوًى',rows[2]['usage_note_ar'])
        self.assertFalse(rows[1]['antonyms'])
