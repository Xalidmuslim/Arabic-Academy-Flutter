import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage320LeftTop(unittest.TestCase):
    def test_exact_print_and_comb_report_not_labeled_authentic(self):
        name = "entries_bayna_print320_left_top_20261217.json"
        m = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertTrue(f"assets/data/{name}" in m["files"])
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["مَشَّطَ", "مُشْطٌ"])
        self.assertEqual(rows[1]["source_provenance"]["printed_headword_variants"], ["مُشْطٌ", "مِشْطٌ"])
        self.assertEqual(rows[1]["example_evidence"][1], "printed_expression_prophetic_attribution_not_established")
        self.assertIn("لَا تَثْبُتُ نِسْبَتُهَا", rows[1]["usage_note_ar"])

    def test_project_and_occupied_existing_ids(self):
        for f,i in [("entries.json","l2u06_018"), ("entries_adjectives_context_20261025.json", "ind_adjective_context_20261025_102")]:
            x = entry(f,i)
            self.assertEqual(x["source_provenance"]["printed_page"], 320)
            self.assertEqual(x["source_provenance"]["print_column"], "left")
            self.assertEqual(x["examples_ar"][2], "أَنْشَأَ مَشْرُوعًا زِرَاعِيًّا، لِمُسَاعَدَةِ أَهْلِ الْقَرْيَةِ.")
        b = entry("entries_bayna_textbook_v2u01_20261209.json", "bayna_textbook_v2u01_061")
        self.assertEqual(b["book_references"][0]["chapter"], 1)
        self.assertEqual(b["examples_ar"][0], "وَجَدَ الْغُرْفَةَ مَشْغُولَةً بِالنَّاسِ.")
