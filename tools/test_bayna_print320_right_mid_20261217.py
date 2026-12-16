import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage320RightMid(unittest.TestCase):
    def test_complaint_roles_separate_and_printed_examples_exact(self):
        name = "entries_bayna_print320_right_mid_20261217.json"
        m = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertTrue(f"assets/data/{name}" in m["files"])
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["مُشْتَكًى", "مُشْتَكٍ", "مَشْدُوهٌ"])
        self.assertEqual(rows[0]["examples_ar"], ["دَافَعَ الْمُشْتَكَى عَنْ نَفْسِهِ."])
        self.assertEqual(rows[1]["examples_ar"], ["عَرَضَ الْمُشْتَكِي الشَّكْوَى عَلَى الْقَاضِي."])
        self.assertIn("مَشْدُوهًا", rows[2]["examples_ar"][0])
        self.assertEqual(rows[0]["source_provenance"]["printed_page"], 320)

    def test_shared_adjective_not_participant(self):
        for f, i in [("entries_level4_draft_15_16.json", "l4u16_019"), ("entries_adjectives_context_20261025.json", "ind_adjective_context_20261025_086")]:
            x = entry(f, i)
            self.assertEqual(x["source_provenance"]["pdf_page"], 323)
            self.assertEqual(x["arabic"], "مُشْتَرَكٌ")
            self.assertIn("مُشْتَرِكٌ", x["grammar"][0])
            self.assertEqual(x["examples_ar"][0], "خَيْرُ الْأَعْمَالِ مَا كَانَ مُشْتَرَكًا بَيْنَ النَّاسِ.")
