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

class PrintedPage322LeftTop(unittest.TestCase):
    def test_author_does_not_replace_the_passive_existing_card(self):
        x = entry("entries_bayna_print322_left_top_20261217.json", "bayna_print322_left_top_20261217_1314")
        self.assertEqual(x["arabic"], normalized("مُصَنِّفٌ"))
        ids = {e["arabic"]: e["id"] for e in load_corpus()["entries"]}
        self.assertEqual(ids[normalized("مُصَنِّفٌ")], x["id"])
        self.assertEqual(ids[normalized("مُصَنَّفٌ")], "ind_adjective_context_20261025_136")
        self.assertIn(normalized("لِسَانِ الْعَرَبِ"), x["examples_ar"][0])

    def test_verse_boundaries_and_same_textbook_id(self):
        x = entry("entries.json", "l2u04_032")
        self.assertEqual(x["examples_ar"][1], normalized("وَتَتَّخِذُونَ مَصَانِعَ لَعَلَّكُمْ تَخْلُدُونَ"))
        self.assertTrue(any("حِصْنٌ" in v for v in x["additional_meanings_ar"]))
        x = entry("entries_bayna_textbook_v4u01_20261210.json", "bayna_textbook_v4u01_061")
        self.assertEqual(x["examples_ar"][2], normalized("وَمَا أَصَابَكُمْ مِنْ مُصِيبَةٍ فَبِمَا كَسَبَتْ أَيْدِيكُمْ"))
        self.assertEqual(x["example_evidence"][2], "printed_quran_excerpt")
        self.assertTrue(any(r["chapter"] == 1 for r in x["book_references"]))
