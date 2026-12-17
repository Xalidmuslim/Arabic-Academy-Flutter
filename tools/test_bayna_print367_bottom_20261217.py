import json
from pathlib import Path
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
class Print367Bottom(unittest.TestCase):
    def test_existing_hijra_preserves_textbook_position_and_arabic_variant(self):
        rows=json.loads((D/'entries_level3_03_04.json').read_text())['entries']
        x=next(e for e in rows if e['id']=='l3u03_005')
        self.assertEqual(x['source_provenance']['print_segment'],'right_bottom')
        self.assertTrue(x['source_provenance']['hadith_parallel_wording_differs'])
        self.assertIn('لِلَّهِ',x['examples_ar'][1])
        self.assertTrue(any(r.get('printed_glossary_position')==56 for r in x['book_references']))
    def test_hijri_example_uses_arabic_digits_and_is_not_article_about_institution(self):
        x,=json.loads((D/'entries_bayna_print367_right_bottom_20261217.json').read_text())['entries']
        self.assertEqual(x['arabic'],'هِجْرِيٌّ')
        self.assertIn('٦٢٢',x['examples_ar'][0])
        self.assertEqual(x['example_evidence'],['printed_source_example','printed_source_example'])
