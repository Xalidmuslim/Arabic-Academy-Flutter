import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print340LeftTop(unittest.TestCase):
    def test_workshop_differs_from_printing_without_losing_source(self):
        top=rows('entries_bayna_print340_left_top_20261217.json')
        self.assertEqual([x['arabic'] for x in top],['مُنْتَصَفٌ','مُنْتَهًى','مَنْجَرَةٌ'])
        e=top[2]
        self.assertEqual(e['source_provenance']['print_column'],'left')
        self.assertEqual(e['source_provenance']['printed_headword'],'مِنْجَرَةٌ')
        self.assertIn('الْمِنْجَرَةِ',e['source_provenance']['printed_example_vocalization_variant'])
        self.assertEqual(e['visual_verification']['status'],'printed_vocalization_conflict_requires_review')
        self.assertIn('الْمَنْجَرَةِ',e['examples_ar'][1])
        self.assertEqual(e['example_evidence'][1],'editorial_example_i3rab_reviewed')
    def test_award_is_received_not_given_by_deedat(self):
        e=next(x for x in rows('entries_bayna_textbook_v2u08_20261210.json') if x['id']=='bayna_textbook_v2u08_047')
        self.assertTrue(e['book_references'])
        self.assertTrue(all(x.startswith('مُنِحَ ') for x in e['examples_ar'][:2]))
        self.assertIn('أَحْمَدُ',e['examples_ar'][1])
        self.assertIn('https://kingfaisalprize.org/ar/mr-ahmad-husein-deedat/',e['sources'])
