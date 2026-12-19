import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path("assets/data")

class HousingCards(unittest.TestCase):
    def test_examples_are_reviewed_without_rekeying(self):
        rows = {r["id"]:r for r in json.loads((ROOT/"entries.json").read_text())["entries"]}
        ids = ("l1u3_012", "l1u3_048", "l1u3_047", "l1u3_023", "l1u3_032", "l1u3_050", "l1u3_015")
        for i,k in enumerate(ids,1):
            row=rows[k]
            ref=next(r for r in row["book_references"] if (r["book"],r["chapter"])==(1,3))
            self.assertEqual(ref["printed_glossary_position"],i)
            self.assertEqual(ref["pdf_glossary_page"],257)
            self.assertEqual(len(row["example_evidence"]),len(row["examples_ar"]))
            self.assertTrue(row["usage_note_ar"])
            self.assertTrue(row["grammar"])
            self.assertTrue(all(normalize("NFC",x)==x for x in row["examples_ar"]))
        self.assertIn("textbook_source_example",rows[ids[0]]["example_evidence"])
        self.assertEqual(rows[ids[0]]["antonyms"],[])
        self.assertIn(normalize("NFC","مُنَجَّدٌ"),rows[ids[-1]]["meaning_ar"])
        self.assertNotIn("أَكْثَرَ مِنْ شَخْصٍ",rows[ids[-1]]["meaning_ar"])
        self.assertIn(normalize("NFC","الْإِثْنَيْنِ"), rows[ids[1]]["usage_note_ar"])
