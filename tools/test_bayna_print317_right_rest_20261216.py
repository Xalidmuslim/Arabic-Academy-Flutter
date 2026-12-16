import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage317RightRest(unittest.TestCase):
    def test_final_headword_and_labels(self):
        manifest = json.loads((DATA / "corpus_manifest.json").read_text())
        name = "entries_bayna_print317_right_rest_20261216.json"
        self.assertIn(f"assets/data/{name}", manifest["files"])
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["مُسْتَعْجِلٌ"])
        self.assertEqual(rows[0]["source_provenance"]["contrasting_picture_caption"], "مُتَمَهِّلٌ")
        self.assertIn("رَأَيْتُهُ يَمْشِي مُسْتَعْجِلًا إِلَى بَيْتِهِ.", rows[0]["examples_ar"])

    def test_old_ids_and_quranic_span(self):
        weak = entry("entries_bayna_textbook_v4u09_20261211.json", "bayna_textbook_v4u09_050")
        self.assertEqual(weak["source_provenance"]["quran_reference"], "4:98")
        self.assertEqual(weak["example_evidence"][1], "printed_quran_full_verse")
        self.assertEqual(weak["examples_ar"][1], "إِلَّا الْمُسْتَضْعَفِينَ مِنَ الرِّجَالِ وَالنِّسَاءِ وَالْوِلْدَانِ لَا يَسْتَطِيعُونَ حِيلَةً وَلَا يَهْتَدُونَ سَبِيلًا")
        self.assertEqual(weak["book_references"][0]["chapter"], 9)
        for f, k in [("entries.json", "l1u8_002"), ("entries_level4_draft_05_06.json", "l4draft05_024")]:
            x = entry(f, k)
            self.assertEqual(x["source_provenance"]["printed_page"], 317)
            self.assertIn("مُسْتَشْفَيَاتٌ", " ".join(x["grammar"]))
