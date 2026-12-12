from pathlib import Path
import json
import unittest
import unicodedata as U

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

def read(file):
    return json.loads((D / file).read_text())

class Printed74RightTest(unittest.TestCase):
    def test_three_distinct_verbs_register_once_and_keep_the_printed_examples(self):
        manifest = read("corpus_manifest.json")["files"]
        file = "entries_bayna_print74_20261212.json"
        self.assertIn("assets/data/" + file, manifest)
        rows = read(file)["entries"][:3]
        self.assertEqual([e["arabic"] for e in rows], list(map(N, ["تَأَذَّى", "تَأَسَّفَ", "تَأَسَّى"])))
        for row in rows:
            self.assertEqual(row["source_provenance"]["printed_page"], 74)
            self.assertEqual(row["source_provenance"]["pdf_page"], 78)
            self.assertEqual(row["example_evidence"], ["printed_source_example"] * 2)
            self.assertEqual(row["book_references"], [])
        self.assertIn(N("لَتَتَأَذَّى"), rows[0]["examples_ar"][1])
        self.assertIn("mainId=13042", rows[0]["sources"][-1])

    def test_visa_preserves_the_base_id_and_legacy_topic(self):
        row = next(e for e in read("entries.json")["entries"] if e["id"] == "l1u13_004")
        self.assertEqual(row["book_reference"]["chapter"], 13)
        self.assertEqual(row["source_provenance"]["printed_page"], 74)
        self.assertIn(N("الْعُبُورِ"), row["meaning_ar"])
        self.assertIn(N("الْبَاكِسْتَانِ"), row["examples_ar"][0])

    def test_left_opening_distinguishes_the_verb_verbal_noun_and_lam_construction(self):
        rows = read("entries_bayna_print74_20261212.json")["entries"][3:6]
        self.assertEqual([e["arabic"] for e in rows], list(map(N, ["تَأَفَّفَ", "تَأَلَّقَ", "تَأَلُّقٌ"])))
        self.assertEqual(rows[1]["example_evidence"], ["printed_source_example"] * 2 + ["editorial_example_i3rab_reviewed"])
        self.assertEqual(rows[2]["source_provenance"]["cross_reference"], N("تَأَلَّقَ"))
        self.assertEqual(rows[2]["example_evidence"], ["editorial_example_i3rab_reviewed"] * 2)
        row = next(e for e in read("entries_bayna_textbook_v4u06_20261211.json")["entries"] if e["id"] == "bayna_textbook_v4u06_006")
        self.assertIn(N("تَأَكَّدَ لِي أَنَّ"), row["examples_ar"][0])
        self.assertEqual(row["book_reference"]["printed_glossary_position"], 6)

    def test_left_tail_preserves_quran_excerpt_and_distinguishes_protection(self):
        rows = read("entries_bayna_print74_20261212.json")["entries"][6:]
        self.assertEqual([e["arabic"] for e in rows], list(map(N, ["تَآمَرَ", "تَأْمِينٌ"])))
        self.assertEqual(rows[1]["example_evidence"], ["printed_source_example"] + ["editorial_example_i3rab_reviewed"] * 2)
        r = next(e for e in read("entries_bayna_textbook_v3u09_20261210.json")["entries"] if e["id"] == "bayna_textbook_v3u09_014")
        self.assertEqual(r["source_provenance"]["cross_reference"], N("أَنَّبَ"))
        self.assertEqual(r["example_evidence"], ["editorial_example_i3rab_reviewed"])
        t = next(e for e in read("entries_level2_11_12.json")["entries"] if e["id"] == "l2u11_033")
        self.assertEqual(t["example_evidence"][:3], ["printed_source_example"] * 3)
        self.assertEqual(t["examples_ar"][2], N("﴿لَقَدْ تَابَ اللَّهُ عَلَى النَّبِيِّ وَالْمُهَاجِرِينَ وَالْأَنْصَارِ﴾"))
