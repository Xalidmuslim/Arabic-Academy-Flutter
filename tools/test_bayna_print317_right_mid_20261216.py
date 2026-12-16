import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

class PrintedPage317RightMiddle(unittest.TestCase):
    def setUp(self):
        manifest = json.loads((DATA / "corpus_manifest.json").read_text())
        name = "entries_bayna_print317_right_mid_20261216.json"
        self.assertIn(f"assets/data/{name}", manifest["files"])
        self.rows = json.loads((DATA / name).read_text())["entries"]

    def test_confirmed_headwords_do_not_replace_existing_user_word(self):
        self.assertEqual([x["arabic"] for x in self.rows], ["مُسْتَخْدَمٌ", "مُسْتَخِفٌّ", "مُسْتَرَدٌّ"])
        source = self.rows[0]["source_provenance"]
        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (317, 320, "right"))
        original = json.loads((DATA / "entries_level4_draft_03_04.json").read_text())["entries"]
        self.assertEqual(next(x for x in original if x["id"] == "l4draft03_006")["arabic"], "مُسْتَخْدِمٌ")

    def test_attested_examples_and_attribution(self):
        used, disdain, returned = self.rows
        self.assertEqual(len(used["examples_ar"]), 3)
        self.assertIn("أَخِي مُسْتَخْدَمٌ فِي شَرِكَةِ النَّقْلِ.", used["examples_ar"])
        self.assertIn("شَعَرَ مِنْ كَلَامِهِ أَنَّهُ مُسْتَخِفٌّ بِهِ.", disdain["examples_ar"])
        self.assertEqual(returned["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])
        self.assertEqual(returned["examples_ar"][0], "الْبِضَاعَةُ التَّالِفَةُ مُسْتَرَدَّةٌ.")
