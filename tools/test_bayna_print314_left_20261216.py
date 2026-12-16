import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entries(file):
    return json.loads((DATA / file).read_text())["entries"]

class LeftColumn314Test(unittest.TestCase):
    def test_four_missing_heads_with_training_continuation(self):
        manifest = json.loads((DATA / "corpus_manifest.json").read_text())
        name = "entries_bayna_print314_left_20261216.json"
        self.assertIn(f"assets/data/{name}", manifest["files"])
        rows = entries(name)
        self.assertEqual([x["arabic"] for x in rows], ["مُرَقَّعٌ", "مَرْكَبٌ", "مَرْمَرٌ", "مَرَّنَ"])
        trainer = rows[-1]
        self.assertEqual(trainer["source_provenance"]["printed_example_continuation"],
                         {"printed_page": 315, "pdf_page": 318, "column": "right"})
        self.assertIn("يُمَرِّنُ الْمُدَرِّبُ الْفَرِيقَ عَلَى السِّبَاحَةِ.", trainer["examples_ar"])
        self.assertEqual(trainer["example_evidence"], ["printed_source_example"] * 2)

    def test_center_keeps_geometric_and_administrative_senses(self):
        for f, id in [
            ("entries.json", "l2u04_013"),
            ("entries_level2_13_14.json", "l2u13_011"),
            ("entries_level3_03_04.json", "l3u03_028"),
            ("entries_semantic_disambiguation_20261025.json", "semantic_polysemy_20261025_032"),
            ("entries_daily_travel_20261025.json", "editorial_daily_travel_20261025_049"),
        ]:
            row = next(e for e in entries(f) if e["id"] == id)
            p = row["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (314, 317, "left"))
            self.assertTrue(any("الدَّائِرَةِ" in m for m in row["additional_meanings_ar"]))
            self.assertTrue(any("قِسْمٌ إِدَارِيٌّ" in m for m in row["additional_meanings_ar"]))
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
