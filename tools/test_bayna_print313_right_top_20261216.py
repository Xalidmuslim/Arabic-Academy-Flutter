import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
MANIFEST = DATA / "corpus_manifest.json"
FILES = {
    "entries_adjectives_material_20261025.json": "ind_adjective_material_20261025_060",
    "entries_bayna_textbook_v2u10_20261210.json": "bayna_textbook_v2u10_043",
    "entries_bayna_print313_right_top_20261216.json": "bayna_print313_right_top_20261216_1239",
    "entries_level2_07_08.json": "l2u08_021",
}


class VerifiedPage313RightTop(unittest.TestCase):
    def setUp(self):
        manifest = json.loads(MANIFEST.read_text())
        self.rows = {}
        for file, stable_id in FILES.items():
            self.assertIn(f"assets/data/{file}", manifest["files"])
            entries = json.loads((DATA / file).read_text())["entries"]
            self.rows[stable_id] = next(e for e in entries if e["id"] == stable_id)

    def test_exact_print_and_example_boundaries(self):
        for row in self.rows.values():
            source = row["source_provenance"]
            self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (313, 316, "right"))
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
        times = self.rows["bayna_textbook_v2u10_043"]
        self.assertEqual(times["source_provenance"]["quran_reference"], "41:21")
        self.assertIn("وَهُوَ خَلَقَكُمْ أَوَّلَ مَرَّةٍ", times["examples_ar"])
        self.assertEqual(times["book_references"][0]["printed_glossary_position"], 43)

    def test_retains_prior_rank_and_distinguishes_mattress(self):
        rank = self.rows["l2u08_021"]
        self.assertEqual((rank["book_reference"]["book"], rank["book_reference"]["chapter"]), (2, 8))
        self.assertIn("مَحْشُوٌّ", " ".join(rank["additional_meanings_ar"]))
        self.assertFalse(rank["antonyms"])
        square = self.rows["ind_adjective_material_20261025_060"]
        self.assertIn("مُسْتَطِيلٍ", square["usage_note_ar"])
        self.assertFalse(square["antonyms"])
