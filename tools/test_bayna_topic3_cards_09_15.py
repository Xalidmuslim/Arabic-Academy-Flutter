import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path("assets/data")
N=lambda s:normalize("NFC",s)
IDS=("l1u9_015","demo3","l1u5_035","demo1","l1u3_035","l1u3_049","l1u3_019")

class HousingMiddleCards(unittest.TestCase):
    def test_examples_are_sourced_and_educational_scope_preserved(self):
        rows={r["id"]:r for r in json.loads((ROOT/"entries.json").read_text())["entries"]}
        for number,k in enumerate(IDS,9):
            with self.subTest(position=number):
                row=rows[k]
                ref=next(r for r in row["book_references"] if (r['book'],r['chapter'])==(1,3))
                self.assertEqual(ref['printed_glossary_position'],number)
                self.assertEqual(ref['pdf_glossary_page'],257)
                self.assertEqual(len(row['examples_ar']),len(row['example_evidence']))
                self.assertTrue(all(N(x)==x for x in row['examples_ar']))
                self.assertTrue(row['usage_note_ar'])
                self.assertTrue(row['grammar'])
                if number not in (9,14):
                    self.assertIn('textbook_source_example',row['example_evidence'])
        self.assertIn(N("تَفَضَّلْ"),rows[IDS[4]]['meaning_ar'])
        self.assertIn(N("أَثَالِثُ"),' '.join(rows[IDS[5]]['grammar']))
        self.assertEqual(rows["demo3"]["antonyms"],[])
        self.assertIn(N("كُلٌّ"),' '.join(rows[IDS[2]]['antonyms']))
        overlay=next(x for x in json.loads((ROOT/"reviewed_articles_v1.json").read_text())["entries"] if x['arabic']==N("بَيْتٌ"))
        self.assertTrue(any(x.get("source_url","").endswith("#page=78") for x in overlay['examples']))
