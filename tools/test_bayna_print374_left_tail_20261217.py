import json
import unittest
from pathlib import Path
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / "assets/data"
F = "entries_bayna_print374_left_tail_20261217.json"


def entries(name):
    return json.loads((D / name).read_bytes())["entries"]


class Print374LeftTailTest(unittest.TestCase):
    def test_restored_headwords_citation_and_stable_textbook_ids(self):
        m = json.loads((D / "corpus_manifest.json").read_bytes())
        self.assertEqual(m["files"].count("assets/data/" + F), 1)
        restored = entries(F)
        self.assertEqual([r["arabic"] for r in restored], ["وَالَى", "وَاهِبٌ", "وَبَالٌ"])
        self.assertEqual(restored[2]["source_provenance"]["quran_reference"], "65:9")
        self.assertIn(normalize("NFC", "فَذَاقَتْ وَبَالَ أَمْرِهَا"), restored[2]["examples_ar"])
        for f, i, ex in (
            ("entries_level2_09_10.json", "l2u10_019", "تَعْمَلُ الْمُؤَسَّسَاتُ عَلَى مَنْعِ الْوَبَاءِ."),
            ("entries_bayna_textbook_v3u12_20261210.json", "bayna_textbook_v3u12_061", "وَبَّخَ الْمُدَرِّبُ اللَّاعِبَ عَلَى تَقْصِيرِهِ."),
        ):
            r = next(row for row in entries(f) if row["id"] == i)
            p = r["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (374, 377, "left"))
            self.assertIn(normalize("NFC", ex), r["examples_ar"])
            self.assertTrue(r["book_references"])
