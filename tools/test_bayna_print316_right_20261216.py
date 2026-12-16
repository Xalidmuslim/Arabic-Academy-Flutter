import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage316Right(unittest.TestCase):
    def test_restored_forms_and_vowel_discrepancy(self):
        name = "entries_bayna_print316_right_20261216.json"
        self.assertIn(f"assets/data/{name}", json.loads((DATA / "corpus_manifest.json").read_text())["files"])
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["مَزَقَ", "مُزْنَةٌ", "مَزِيَّةٌ"])
        simple, cloud, merit = rows
        self.assertEqual(simple["visual_verification"]["status"], "printed_vocalization_conflict_requires_review")
        self.assertIn("يَمْزُقُ", simple["source_provenance"]["printed_imperfect"])
        self.assertIn("يَمْزِقُ", " ".join(simple["grammar"]))
        self.assertEqual(cloud["example_evidence"][0], "printed_quran_full_verse")
        self.assertIn("مَزَايَا", " ".join(merit["grammar"]))

    def test_previous_ids_precise_quotes(self):
        tear = entry("entries_practical_textiles_20261025.json", "editorial_textiles_20261025_078")
        self.assertEqual(tear["book_references"][0]["chapter"], 5)
        for f, k in [("entries_practical_crafts_20261025.json", "editorial_crafts_20261025_024"), ("entries_editorial_architecture_20261026.json", "editorial_architecture_20261026_035")]:
            x = entry(f, k)
            self.assertEqual(x["source_provenance"]["printed_page"], 316)
            self.assertEqual(x["examples_ar"][0], "أَقْفَلَ الْبَابَ بِالْمِزْلَاجِ.")
        touch = entry("entries_bayna_textbook_v4u10_20261211.json", "bayna_textbook_v4u10_035")
        self.assertEqual(touch["source_provenance"]["quran_references"], ["56:79", "21:83"])
        self.assertTrue(any("مَسَّنِيَ الضُّرُّ" in x and not x.startswith("وَأَيُّوبَ") for x in touch["examples_ar"]))
        self.assertEqual(touch["book_references"][0]["chapter"], 10)
