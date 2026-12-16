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

class PrintedPage323RightTop(unittest.TestCase):
    def test_exact_printed_quran_excerpt_in_bed_entry(self):
        x = entry("entries_bayna_print323_right_top_20261217.json", "bayna_print323_right_top_20261217_1317")
        self.assertEqual(x["source_provenance"]["printed_page"], 323)
        self.assertEqual(x["source_provenance"]["pdf_page"], 326)
        self.assertEqual(x["examples_ar"][2], normalized("لَبَرَزَ الَّذِينَ كُتِبَ عَلَيْهِمُ الْقَتْلُ إِلَى مَضَاجِعِهِمْ"))
        self.assertEqual(x["example_evidence"][2], "printed_quran_excerpt")

    def test_two_vocalizations_keep_unique_ids_and_meanings(self):
        names = {e["arabic"]: e["id"] for e in load_corpus()["entries"]}
        self.assertEqual(names["مَضْرِبٌ"], "bayna_textbook_v4u07_026")
        self.assertEqual(names["مِضْرَبٌ"], "editorial_sports_20261026_075")
        proverbial = entry("entries_bayna_textbook_v4u07_20261211.json", "bayna_textbook_v4u07_026")
        sports = entry("entries_nouns_sports_recreation_20261026.json", "editorial_sports_20261026_075")
        self.assertEqual(proverbial["source_provenance"]["printed_headword"], "مَضْرِبٌ")
        self.assertEqual(sports["source_provenance"]["printed_headword"], "مِضْرَبٌ")
        self.assertEqual(sports["examples_ar"][0], normalized("ضَرَبَ اللَّاعِبُ الْكُرَةَ بِالْمِضْرَبِ."))
