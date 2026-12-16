import json
import unicodedata
import unittest
from pathlib import Path
from validate_dictionary import load_corpus

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def normalized(value):
    return unicodedata.normalize("NFC", value)

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage323LeftTail(unittest.TestCase):
    def test_three_printed_plural_cross_references(self):
        name = "entries_bayna_print323_left_tail_20261217.json"
        m = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertIn(f"assets/data/{name}", m["files"])
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([(x["arabic"], x["source_provenance"]["cross_reference"]) for x in rows[:3]],
                         [("مَطَارِقُ", "مِطْرَقَةٌ"), ("مَطَاعِمُ", "مَطْعَمٌ"), ("مَطَالِبُ", "مَطْلَبٌ")])
        self.assertTrue(all(x["example_evidence"] == ["editorial_example_i3rab_reviewed"] for x in rows[:3]))

    def test_demand_stays_distinct_from_female_active_participle(self):
        words = {x["arabic"]: x["id"] for x in load_corpus()["entries"]}
        self.assertEqual(words["مُطَالَبَةٌ"], "bayna_print323_left_tail_20261217_1327")
        self.assertEqual(words["مُطَالِبَةٌ"], "bayna_textbook_v4u07_027")
        x = entry("entries_bayna_print323_left_tail_20261217.json", "bayna_print323_left_tail_20261217_1327")
        self.assertEqual(x["examples_ar"][1], normalized("تَرَكَ الْمُطَالَبَةَ بِدُيُونِهِ؛ لِإِفْلَاسِ الْمَدِينِينَ."))
        self.assertEqual(x["example_evidence"], ["printed_source_example", "printed_source_example"])

    def test_rubber_and_kitchen_keep_existing_links_and_examples(self):
        x = entry("entries_bayna_textbook_v2u13_20261210.json", "bayna_textbook_v2u13_037")
        self.assertEqual(x["arabic"], normalized("مَطَّاطٌ"))
        self.assertTrue(any(r["chapter"] == 13 for r in x["book_references"]))
        self.assertEqual(x["examples_ar"][0], normalized("تُصَدِّرُ بِلَادِي الْمَطَّاطَ إِلَى كُلِّ أَنْحَاءِ الْعَالَمِ."))
        x = entry("entries.json", "demo_new2")
        self.assertEqual(x["source_provenance"]["printed_page"], 323)
        self.assertEqual(x["examples_ar"][1], "فِي الْمَطْبَخِ فُرْنٌ كَبِيرٌ.")
