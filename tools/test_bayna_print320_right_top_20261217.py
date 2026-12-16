import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage320RightTop(unittest.TestCase):
    def test_plural_cross_reference_and_i3rab_examples(self):
        name = "entries_bayna_print320_right_top_20261217.json"
        m = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertTrue(f"assets/data/{name}" in m["files"])
        x = entry(name, "bayna_print320_right_top_20261217_1290")
        self.assertEqual(x["source_provenance"]["cross_reference"], "مَشْرُوعٌ")
        self.assertEqual(x["example_evidence"], ["editorial_example_i3rab_reviewed"] * 2)
        self.assertIn("فِي مَشَارِيعَ مُتَنَوِّعَةٍ.", x["examples_ar"][0])
        self.assertIn("فِي مَشَارِيعِ الْمَدْرَسَةِ.", x["examples_ar"][1])

    def test_existing_textbook_cards_preserve_earlier_senses(self):
        x = entry("entries_bayna_textbook_v3u16_20261208.json", "bayna_textbook_v3u16_057")
        self.assertEqual(x["source_provenance"]["printed_page"], 320)
        self.assertEqual(x["book_references"][0]["chapter"], 16)
        self.assertTrue(any("مُزْدَلِفَةُ" in y for y in x["additional_meanings_ar"]))
        x = entry("entries_bayna_textbook_v1u3_20261209.json", "bayna_textbook_v1u3_048")
        self.assertEqual(x["book_references"][0]["chapter"], 3)
        self.assertEqual(x["examples_ar"][0], "يَهْوَى الْأَطْفَالُ مُشَاهَدَةَ الرُّسُومِ الْمُتَحَرِّكَةِ فِي التِّلْفَازِ.")
