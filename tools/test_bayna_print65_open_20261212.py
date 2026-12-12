import json
from pathlib import Path
import unicodedata as U
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: U.normalize("NFC", s)


class PrintedPage65OpeningTest(unittest.TestCase):
    def test_opening_uses_existing_verb_and_separates_book_examples(self):
        manifest = json.loads((D / "corpus_manifest.json").read_text())
        name = "entries_bayna_print65_20261212.json"
        self.assertIn("assets/data/" + name, manifest["files"])
        plant = json.loads((D / name).read_text())["entries"][0]
        v = next(e for e in json.loads((D / "entries_bayna_textbook_v4u12_20261212.json").read_text())["entries"]
                 if e["id"] == "bayna_textbook_v4u12_012")
        for e, h, count in ((v, "بَالَى", 2), (plant, "بَامِيَة", 0)):
            p = e["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"], p["printed_headword"]), (65, 69, N(h)))
            self.assertEqual(e["example_evidence"].count("printed_source_example"), count)
            self.assertEqual(len(e["example_evidence"]), len(e["examples_ar"]))
        self.assertEqual(v["book_references"][0]["printed_lesson_page"], 301)
        self.assertIn(N("لَا يُشْتَرَطُ النَّفْيُ"), v["usage_note_ar"])

    def test_p65_two_ban_positions_and_explicit_examples(self):
        new = json.loads((D / "entries_bayna_print65_20261212.json").read_text())["entries"]
        ban, price, oath = new[1:4]
        self.assertEqual([x["arabic"] for x in (ban, price, oath)], [N(w) for w in ("بَانَ", "بَاهِظٌ", "بَايَعَ")])
        self.assertEqual(ban["source_provenance"]["distinct_printed_glosses"],
                         [N("يَبِينُ بَيَانًا: ظَهَرَ وَوَضَحَ"), N("يَبِينُ بَوْنًا: بَعُدَ وَنَأَى")])
        self.assertEqual([x["example_evidence"].count("printed_source_example") for x in (ban, price, oath)], [2, 1, 2])
        self.assertEqual(oath["examples_ar"][-1], N("إِنَّ الَّذِينَ يُبَايِعُونَكَ إِنَّمَا يُبَايِعُونَ اللَّهَ."))

    def test_p65_right_column_keeps_plural_and_broadcast_sources(self):
        new = json.loads((D / "entries_bayna_print65_20261212.json").read_text())["entries"]
        parrot, oil, epithet, seas = new[4:8]
        self.assertEqual([x["arabic"] for x in (parrot, oil, epithet, seas)],
                         [N(w) for w in ("بَبَّغَاءُ", "بِتْرُولٌ", "بَتُولٌ", "بِحَارٌ")])
        self.assertEqual(seas["source_provenance"]["cross_reference"], "بَحْر")
        self.assertEqual([x["example_evidence"].count("printed_source_example") for x in (parrot, oil, epithet, seas)],
                         [0, 0, 1, 0])
        v = next(x for x in json.loads((D / "entries_bayna_textbook_v2u12_20261210.json").read_text())["entries"]
                 if x["id"] == "bayna_textbook_v2u12_013")
        self.assertEqual(v["book_references"][0]["printed_lesson_page"], 315)
        self.assertEqual(v["source_provenance"]["pdf_page"], 69)
        self.assertEqual(v["example_evidence"].count("printed_source_example"), 3)
        self.assertIn(N("وَبَثَّ مِنْهُمَا رِجَالًا كَثِيرًا وَنِسَاءً."), v["examples_ar"])

    def test_p65_left_keeps_printed_senses_and_distinguishes_cross_references(self):
        new = json.loads((D / "entries_bayna_print65_20261212.json").read_text())["entries"][8:]
        self.assertEqual([N(x["arabic"]) for x in new],
                         [N(x) for x in ("بَحْتٌ", "بُحُوثٌ", "بُحُورٌ", "بُحَيْرَاتٌ")])
        self.assertEqual([x["source_provenance"].get("cross_reference") for x in new],
                         [None, "بَحْث", "بَحْر", "بُحَيْرَة"])
        rows = {}
        for file in ("entries.json", "entries_level3_13_14.json", "entries_nouns_transport_20261025.json"):
            value = json.loads((D / file).read_text())
            rows.update({r["id"]: r for r in value["entries"]})
        ids = ("ind_noun_transport_20261026_095", "l2u05_001", "l2u05_028",
               "l1u10_019", "l3u14_007", "l3u14_011")
        for key, count in zip(ids, (0, 2, 2, 2, 1, 1)):
            with self.subTest(key=key):
                row = rows[key]
                self.assertEqual(row["source_provenance"]["pdf_page"], 69)
                self.assertEqual(row["example_evidence"].count("printed_source_example"), count)
                self.assertEqual(len(row["example_evidence"]), len(row["examples_ar"]))
        self.assertIn(N("فَبَعَثَ اللَّهُ غُرَابًا يَبْحَثُ فِي الْأَرْضِ."), rows["l2u05_028"]["examples_ar"])
        self.assertIn(N("أَمَّا السَّفِينَةُ فَكَانَتْ لِمَسَاكِينَ يَعْمَلُونَ فِي الْبَحْرِ."), rows["l1u10_019"]["examples_ar"])
        self.assertIn(N("مَلَّاحٌ"), rows[ids[0]]["synonyms"])
        self.assertIn(N("خَالِصٌ"), new[0]["synonyms"])
