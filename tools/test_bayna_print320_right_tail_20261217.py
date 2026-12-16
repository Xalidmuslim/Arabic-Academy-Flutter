import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage320RightTail(unittest.TestCase):
    def test_exact_common_quote_and_separate_honorific(self):
        name = "entries_bayna_print320_right_tail_20261217.json"
        m = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertTrue(f"assets/data/{name}" in m["files"])
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["مَشْرَبٌ", "مُشَرَّفٌ"])
        self.assertEqual(rows[0]["examples_ar"][0], "قَدْ عَلِمَ كُلُّ أُنَاسٍ مَشْرَبَهُمْ")
        self.assertEqual(rows[0]["source_provenance"]["quran_references"], ["2:60", "7:160"])
        self.assertEqual(entry("entries_nouns_education_20261025.json", "ind_noun_education_20261025_077")["arabic"], "مُشْرِفٌ")

    def test_cross_column_entry_keeps_two_senses_and_id(self):
        x = entry("entries_bayna_textbook_v3u03_20261210.json", "bayna_textbook_v3u03_038")
        self.assertEqual(x["source_provenance"]["printed_page"], 320)
        self.assertTrue(x["source_provenance"]["continues_in_left_column"])
        self.assertEqual(x["book_references"][0]["chapter"], 3)
        self.assertEqual(x["examples_ar"][0], "خَاطَ ثَوْبَهُ الْمَشْرُوطَ.")
        self.assertIn("دَرَجَاتٍ عَالِيَةٍ", x["examples_ar"][1])
        self.assertIn("بِإِتْمَامِ الطَّلَبِ", x["examples_ar"][2])
        y = entry("entries_bayna_textbook_v3u15_20261208.json", "bayna_textbook_v3u15_039")
        self.assertEqual(y["book_references"][0]["chapter"], 15)
        self.assertEqual(y["source_provenance"]["pdf_page"], 323)
