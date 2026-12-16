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

class PrintedPage321LeftTail(unittest.TestCase):
    def test_exact_printed_quran_excerpt_not_the_rest_of_the_verse(self):
        x = entry("entries_bayna_print321_left_tail_20261217.json", "bayna_print321_left_tail_20261217_1309")
        self.assertEqual(x["source_provenance"]["quran_reference"], "3:81")
        self.assertEqual(x["examples_ar"][3], normalized("ثُمَّ جَاءَكُمْ رَسُولٌ مُصَدِّقٌ لِمَا مَعَكُمْ"))
        self.assertEqual(x["example_evidence"][3], "printed_quran_excerpt")
        self.assertIn(normalized("مُصَدَّقٌ"), x["grammar"][0])

    def test_country_and_common_noun_remain_distinct_at_runtime(self):
        ids = {e["arabic"]: e["id"] for e in load_corpus()["entries"]}
        self.assertEqual(ids["مِصْرُ"], "level1_topic1_056")
        self.assertEqual(ids["مِصْرٌ"], "bayna_print321_left_tail_20261217_1310")
        for f,i,s in [("entries.json","level1_topic1_056",2),
                      ("entries_bayna_print321_left_tail_20261217.json","bayna_print321_left_tail_20261217_1310",1)]:
            x = entry(f,i)
            self.assertEqual(x["source_provenance"]["editorial_split_printed_sense"], s)
            self.assertEqual(x["source_provenance"]["continued_on_printed_page"], 322)
            self.assertEqual(x["source_provenance"]["continued_on_pdf_page"], 325)
        x = entry("entries.json","l2u05_006")
        self.assertEqual(x["source_provenance"]["printed_page"], 321)
        self.assertTrue(any("النَّحْوِ" in v for v in x["additional_meanings_ar"]))
