import json
from pathlib import Path
import unicodedata as U
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

class PrintedPage67Test(unittest.TestCase):
    def test_opening_keeps_distinct_uses_and_existing_ids(self):
        def read(name):
            return json.loads((D / name).read_text())["entries"]
        new = read("entries_bayna_print67_20261212.json")[:3]
        old = [
            next(e for e in read("entries_bayna_textbook_v3u14_20261207.json") if e["id"] == "bayna_textbook_v3u14_016"),
            next(e for e in read("entries_nouns_education_20261025.json") if e["id"] == "ind_noun_education_20261025_063"),
        ]
        for e, h, count in zip(old + new, ("بَدِيعٌ", "بَدِيلٌ", "بَدِينٌ", "بَذَاءَة", "بَذَخ"), (2,1,0,1,1)):
            self.assertEqual(e["source_provenance"]["printed_headword"], N(h))
            self.assertEqual(e["source_provenance"]["pdf_page"], 71)
            self.assertEqual(e["example_evidence"].count("printed_source_example"), count)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))
        self.assertEqual(old[0]["examples_ar"][1], N("بَدِيعُ السَّمَاوَاتِ وَالْأَرْضِ."))
        self.assertEqual(old[0]["book_references"][0]["printed_glossary_position"], 16)

    def test_seed_and_waste_stay_separate_and_plural_keeps_textbook_id(self):
        def read(name):
            return json.loads((D / name).read_text())["entries"]
        waste = read("entries_bayna_print67_20261212.json")[3]
        self.assertEqual(waste["arabic"], N("بَذَّرَ"))
        self.assertEqual(waste["examples_ar"][0], N("وَلَا تُبَذِّرْ تَبْذِيرًا إِنَّ الْمُبَذِّرِينَ كَانُوا إِخْوَانَ الشَّيَاطِينِ."))
        for file, key, title, count in (
            ("entries_editorial_agriculture_20261026.json","editorial_agriculture_20261026_040","بَذْرٌ",1),
            ("entries_bayna_textbook_v4u07_20261211.json","bayna_textbook_v4u07_009","بَذَلَ",1),
            ("entries_bayna_textbook_v3u14_20261207.json","bayna_textbook_v3u14_017","بُذُور",0),
        ):
            e = next(e for e in read(file) if e["id"] == key)
            self.assertEqual(e["source_provenance"]["printed_headword"], N(title))
            self.assertEqual(e["example_evidence"].count("printed_source_example"), count)
        self.assertEqual(e["source_provenance"]["cross_reference"], "بَذْر")
        self.assertEqual(e["book_references"][0]["printed_glossary_position"], 17)

    def test_four_bar_forms_are_distinct_and_exact_examples_are_kept(self):
        def read(name):
            return json.loads((D / name).read_text())["entries"]
        specs = [
            ("entries_level3_13_14.json","l3u13_003","بِرٌّ",3),
            ("entries.json","l1u10_018","بَرٌّ",1),
            ("entries_bayna_textbook_v3u13_20261210.json","bayna_textbook_v3u13_013","بَرَّ",3),
            ("entries_bayna_print67_20261212.json","bayna_print67_20261212_005","بُرٌّ",1),
        ]
        for file, key, title, count in specs:
            e = next(e for e in read(file) if e["id"] == key)
            self.assertEqual(N(e["arabic"]), N(title))
            self.assertEqual(e["source_provenance"]["printed_headword"], N(title))
            self.assertEqual(e["example_evidence"].count("printed_source_example"), count)
            if key == "l3u13_003":
                self.assertEqual(e["examples_ar"][1], N("الْبِرُّ حُسْنُ الْخُلُقِ."))
            if key == "l1u10_018":
                self.assertTrue(e["examples_ar"][0].endswith("إِذَا هُمْ يُشْرِكُونَ."))
