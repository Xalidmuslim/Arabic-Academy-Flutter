import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def normalized(value):
    return unicodedata.normalize("NFC", value)

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage322LeftTail(unittest.TestCase):
    def test_plural_varies_on_adjacent_printed_pages(self):
        x = entry("entries_level4_draft_01_02.json", "l4draft02_038")
        self.assertEqual(x["source_provenance"]["printed_plural"], "مَصَائِرُ")
        self.assertEqual(x["source_provenance"]["related_plural_headword"], "مَصَايِرُ")
        self.assertEqual(x["source_provenance"]["related_plural_printed_page"], 321)
        self.assertEqual(x["examples_ar"][1], normalized("فَإِنَّ مَصِيرَكُمْ إِلَى النَّارِ"))

    def test_beds_reference_and_harassment_print_example(self):
        name = "entries_bayna_print322_left_tail_20261217.json"
        x = entry(name, "bayna_print322_left_tail_20261217_1315")
        self.assertEqual(x["source_provenance"]["cross_reference"], "مَضْجَعٌ")
        self.assertEqual(x["example_evidence"], ["editorial_example_i3rab_reviewed"])
        x = entry(name, "bayna_print322_left_tail_20261217_1316")
        self.assertEqual(x["examples_ar"], [normalized("تَرَكَ بِلَادَهُ بِسَبَبِ الْمُضَايَقَاتِ الْأَمْنِيَّةِ.")])
        self.assertEqual(x["example_evidence"], ["printed_source_example"])
