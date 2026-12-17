import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def row(file,i):
    return next(e for e in json.loads((D/file).read_text())['entries'] if e['id']==i)
class Print339LeftTop(unittest.TestCase):
    def test_existing_forms_and_references(self):
        for f,i in [('entries_level4_draft_13_14.json','l4u13_013'),('entries.json','l2u01_020'),('entries.json','l2u02_025'),('entries_nouns_education_20261025.json','ind_noun_education_20261025_075')]:
            a=row(f,i)
            self.assertEqual(a['source_provenance']['print_column'],'left')
            self.assertEqual(a['source_provenance']['printed_page'],339)
            self.assertTrue(a['synonyms'])
        e=row('entries_bayna_print339_left_top_20261217.json','bayna_print339_left_top_20261217_1477')
        self.assertEqual(e['source_provenance']['cross_reference'],'مَنْكِبٌ')
        self.assertEqual(e['example_evidence'],['editorial_example_i3rab_reviewed'])
    def test_printer_quote_and_legacy_book_binding(self):
        a=row('entries_bayna_textbook_v3u13_20261210.json','bayna_textbook_v3u13_063')
        self.assertTrue(a['book_references'])
        self.assertEqual(a['source_provenance']['quran_reference'],'37:102')
        self.assertEqual(a['examples_ar'][1],u.normalize('NFC','إِنِّي أَرَى فِي الْمَنَامِ أَنِّي أَذْبَحُكَ'))
        self.assertEqual(a['example_evidence'][1],'printed_quran_excerpt')
