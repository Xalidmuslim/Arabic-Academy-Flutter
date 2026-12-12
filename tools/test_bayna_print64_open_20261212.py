import json
from pathlib import Path
import unicodedata as U
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: U.normalize("NFC", s)


class PrintedPage64OpeningTest(unittest.TestCase):
    def test_three_printed_headings_preserve_weather_card(self):
        manifest = json.loads((D / "corpus_manifest.json").read_text())
        name = "entries_bayna_print64_20261212.json"
        self.assertIn("assets/data/" + name, manifest["files"])
        a, b = json.loads((D / name).read_text())["entries"][:2]
        c = next(e for e in json.loads((D / "entries.json").read_text())["entries"] if e["id"] == "l1u10_013")
        self.assertEqual([x["arabic"] for x in (a, b, c)], ["الْبَارِئُ", "الْبَارِحَةُ", "بَارِدٌ"])
        for x, h, count in zip((a, b, c), ("بَارِئ", "بَارِحَة", "بَارِد"), (1, 1, 2)):
            p = x["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"], p["printed_headword"]), (64, 68, N(h)))
            self.assertEqual(x["example_evidence"].count("printed_source_example"), count)
            self.assertEqual(len(x["examples_ar"]), len(x["example_evidence"]))
        self.assertEqual(c["book_references"][0]["printed_lesson_page"], 268)
        self.assertEqual(a["antonyms"], [])
        self.assertEqual(a["examples_ar"], [N("هُوَ اللَّهُ الْخَالِقُ الْبَارِئُ الْمُصَوِّرُ.")])
        self.assertIn(N("الصَّوْمُ فِي الشِّتَاءِ الْغَنِيمَةُ الْبَارِدَةُ."), c["examples_ar"])

    def test_homographs_remain_separate_and_blessing_retains_lessons(self):
        new = json.loads((D / "entries_bayna_print64_20261212.json").read_text())["entries"]
        v, adjective, skill = new[2:5]
        self.assertEqual([x["arabic"] for x in (v, adjective, skill)], ["بَارَزَ", "بَارِزٌ", "بَارِعٌ"])
        self.assertFalse(any(x == "printed_source_example" for x in v["example_evidence"]))
        bless = next(e for e in json.loads((D / "entries.json").read_text())["entries"] if e["id"] == "l1u10_028")
        self.assertTrue(bless["book_references"])
        self.assertEqual(bless["source_provenance"]["printed_page"], 64)
        self.assertIn(N("بُورِكَ لِأُمَّتِي فِي بُكُورِهَا."), bless["examples_ar"])
        self.assertEqual(bless["example_evidence"].count("printed_source_example"), 3)

    def test_right_column_final_headings_and_cross_reference(self):
        new = json.loads((D / "entries_bayna_print64_20261212.json").read_text())["entries"]
        powder, peas, high = new[5:8]
        self.assertEqual([x["arabic"] for x in (powder, peas, high)], [N(w) for w in ("بَارُودٌ", "الْبَازِلَّاءُ", "بَاسِقٌ")])
        self.assertTrue(all(x["source_provenance"]["pdf_page"] == 68 for x in (powder, peas, high)))
        self.assertEqual(peas["source_provenance"]["cross_reference"], N("بِسِلَّة"))
        self.assertEqual(powder["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(high["example_evidence"].count("printed_source_example"), 2)

    def test_left_column_headwords_keep_textbook_sources(self):
        scoped = [
            ("entries_advanced_verbs_20261025.json", "l4independent_20261025_b_056", "بَاشَرَ", 2),
            ("entries_bayna_textbook_v4u02_20261211.json", "bayna_textbook_v4u02_022", "بَاطِل", 2),
            ("entries_bayna_textbook_v4u16_20261212.json", "bayna_textbook_v4u16_011", "بَاطِن", 3),
            ("entries.json", "l1u3_038", "بَاعَ", 1),
        ]
        for file, ident, head, count in scoped:
            entries = json.loads((D / file).read_text())["entries"]
            row = next(e for e in entries if e["id"] == ident)
            self.assertEqual(row["source_provenance"]["printed_headword"], N(head))
            self.assertEqual(row["source_provenance"]["pdf_page"], 68)
            self.assertEqual(row["example_evidence"].count("printed_source_example"), count)
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
            if ident != "l4independent_20261025_b_056":
                self.assertTrue(row["book_references"])

    def test_p64_last_six_keep_three_bal_homographs_and_exact_verse_boundaries(self):
        new = json.loads((D / "entries_bayna_print64_20261212.json").read_text())["entries"]
        v, exaggerate, reach = new[8:]
        self.assertEqual([x["arabic"] for x in (v, exaggerate, reach)], ["بَالَ", "بَالَغَ", "بَالِغٌ"])
        for x, count in zip((v, exaggerate, reach), (1, 2, 4)):
            self.assertEqual(x["source_provenance"]["printed_page"], 64)
            self.assertEqual(x["example_evidence"].count("printed_source_example"), count)
        self.assertEqual(reach["examples_ar"][-2:], [N("إِنَّ اللَّهَ بَالِغُ أَمْرِهِ."), N("هَدْيًا بَالِغَ الْكَعْبَةِ.")])
        for file, ident, h, count in (
            ("entries_bayna_textbook_v1u15_20261209.json", "bayna_textbook_v1u15_011", "بَاقٍ", 1),
            ("entries_practical_textiles_20261025.json", "editorial_textiles_20261025_090", "بَالٍ", 1),
            ("entries_bayna_textbook_v2u14_20261210.json", "bayna_textbook_v2u14_010", "بَالٌ", 2),
        ):
            e = next(row for row in json.loads((D / file).read_text())["entries"] if row["id"] == ident)
            self.assertEqual(e["source_provenance"]["printed_headword"], N(h))
            self.assertEqual(e["example_evidence"].count("printed_source_example"), count)
