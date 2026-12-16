import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
NEW = "entries_bayna_print313_right_tail_20261216.json"

def entries(name):
    return json.loads((DATA / name).read_text())["entries"]

class VerifiedPage313RightTail(unittest.TestCase):
    def test_two_restored_heads_full_verse_and_no_synthetic_reference(self):
        names = json.loads((DATA / "corpus_manifest.json").read_text())["files"]
        self.assertTrue(f"assets/data/{NEW}" in names, NEW)
        a,b = entries(NEW)
        self.assertEqual((a["arabic"], b["arabic"]), ("مُرْتَقِبٌ", "مَرْجٌ"))
        self.assertEqual(a["source_provenance"]["quran_reference"], "44:59")
        self.assertEqual(a["examples_ar"][-1], "فَارْتَقِبْ إِنَّهُمْ مُرْتَقِبُونَ")
        self.assertFalse(a["book_references"] or b["book_references"])

    def test_existing_entries_keep_source_scope_and_distinct_marah(self):
        for f, i, token in (
            ("entries_bayna_textbook_v4u06_20261211.json", "bayna_textbook_v4u06_028", "مَوْعِدٍ"),
            ("entries_bayna_textbook_v3u01_20261210.json", "bayna_textbook_v3u01_029", "رَاجِعٌ"),
            ("entries_adjectives_context_20261025.json", "ind_adjective_context_20261025_061", "مُنْخَفِضٌ"),
            ("entries_level3_07_08.json", "l3u08_008", "مَصْدَرٌ"),
            ("entries_adjectives_character_20261025.json", "ind_adjective_character_20261025_048", "صِفَةٌ"),
        ):
            row = next(e for e in entries(f) if e["id"] == i)
            source = row["source_provenance"]
            self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (313, 316, "right"))
            self.assertIn(token, json.dumps(row, ensure_ascii=False))
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
