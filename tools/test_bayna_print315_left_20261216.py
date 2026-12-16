import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage315Left(unittest.TestCase):
    def test_restored_forms_and_exact_print(self):
        manifest = json.loads((DATA / "corpus_manifest.json").read_text())
        name = "entries_bayna_print315_left_20261216.json"
        self.assertIn(f"assets/data/{name}", manifest["files"])
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["مَزَجَ", "مُزَخْرَفٌ"])
        self.assertIn("يَمْزُجُ", " ".join(rows[0]["grammar"]))
        self.assertIn("لَا تَمْزُجِ الْحَلِيبَ بِالْمَاءِ.", rows[0]["examples_ar"])

    def test_source_links_preserved_and_annoying_example_crosses_page(self):
        site = entry("entries.json", "l1u14_011")
        self.assertEqual(site["arabic"], "مُزْدَلِفَةُ")
        self.assertTrue(any(r["book"] == 1 and r["chapter"] == 14 for r in site["book_references"]))
        noise = entry("entries_bayna_textbook_v4u12_20261212.json", "bayna_textbook_v4u12_050")
        src = noise["source_provenance"]
        self.assertEqual((src["printed_page"], src["pdf_page"], src["print_column"]), (315, 318, "left"))
        self.assertEqual(src["printed_example_continuation"], {"printed_page": 316, "pdf_page": 319, "column": "right"})
        self.assertIn("صُرَاخُ الطِّفْلِ فِي اللَّيْلِ مُزْعِجٌ.", noise["examples_ar"])
