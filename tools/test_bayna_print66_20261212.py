import json
from pathlib import Path
import unicodedata as U
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"


class PrintedPage66OpeningTest(unittest.TestCase):
    def test_exact_print_forms_and_separated_examples(self):
        manifest = json.loads((D / "corpus_manifest.json").read_text())
        name = "entries_bayna_print66_20261212.json"
        self.assertIn("assets/data/" + name, manifest["files"])
        verb, source, incense = json.loads((D / name).read_text())["entries"][:3]
        adj = next(e for e in json.loads((D / "entries_adjectives_character_20261025.json").read_text())["entries"]
                   if e["id"] == "ind_adjective_character_20261025_074")
        for e, h, count in zip((verb, source, incense, adj), ("بَخِلَ", "بُخْل", "بَخُورٌ", "بَخِيلٌ"), (2, 0, 1, 1)):
            with self.subTest(headword=h):
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["printed_headword"]), (66, 70, h))
                self.assertEqual(e["example_evidence"].count("printed_source_example"), count)
                self.assertEqual(len(e["example_evidence"]), len(e["examples_ar"]))
        self.assertEqual(source["source_provenance"]["cross_reference"], "بَخِلَ")
        self.assertEqual(verb["examples_ar"][1], U.normalize("NFC", "وَمَنْ يَبْخَلْ فَإِنَّمَا يَبْخَلُ عَنْ نَفْسِهِ."))
        self.assertIn("كَرِيمٌ", adj["antonyms"])

    def test_p66_right_distinguishes_hamza_and_original_example_boundaries(self):
        rows = {}
        for file in ("entries.json", "entries_level3_15_16.json",
                     "entries_bayna_print66_20261212.json", "entries_bayna_textbook_v3u12_20261210.json",
                     "entries_bayna_textbook_v4u04_20261211.json"):
            rows.update({r["id"]: r for r in json.loads((D / file).read_text())["entries"]})
        ids = ("l1u7_023", "bayna_textbook_v3u12_013", "bayna_print66_20261212_004",
               "l3u16_014", "bayna_textbook_v4u04_011")
        for id, head, n in zip(ids, ("بَدَأَ", "بَدَا", "بَدَانَة", "بِدَايَة", "بَدَّدَ"),
                               (2, 1, 1, 1, 1)):
            with self.subTest(head=head):
                e = rows[id]
                self.assertEqual(e["source_provenance"]["printed_headword"], U.normalize("NFC", head))
                self.assertEqual(e["source_provenance"]["pdf_page"], 70)
                self.assertEqual(e["example_evidence"].count("printed_source_example"), n)
                self.assertEqual(len(e["example_evidence"]), len(e["examples_ar"]))
        self.assertEqual(rows[ids[0]]["examples_ar"][:2], [
            U.normalize("NFC", "فَبَدَأَ بِأَوْعِيَتِهِمْ قَبْلَ وِعَاءِ أَخِيهِ."),
            U.normalize("NFC", "قُلِ اللَّهُ يَبْدَأُ الْخَلْقَ ثُمَّ يُعِيدُهُ."),
        ])
        self.assertIn("نِهَايَةٌ", rows[ids[3]]["antonyms"])

    def test_p66_left_opening_full_moon_verb_and_hadith(self):
        new = json.loads((D / "entries_bayna_print66_20261212.json").read_text())["entries"][4:6]
        self.assertEqual([x["arabic"] for x in new], ["بَدَرَ", "بِدَعٌ"])
        self.assertEqual(new[1]["source_provenance"]["cross_reference"], "بِدْعَة")
        for file, key, count in (
            ("entries_advanced_astronomy_20261025.json", "editorial_astronomy_20261025_022", 1),
            ("entries_bayna_textbook_v4u08_20261211.json", "bayna_textbook_v4u08_013", 2),
        ):
            e = next(e for e in json.loads((D / file).read_text())["entries"] if e["id"] == key)
            self.assertEqual(e["source_provenance"]["pdf_page"], 70)
            self.assertEqual(e["example_evidence"].count("printed_source_example"), count)
            self.assertEqual(len(e["example_evidence"]), len(e["examples_ar"]))
        self.assertEqual(e["examples_ar"][1], U.normalize("NFC", "كُلُّ بِدْعَةٍ ضَلَالَةٌ."))
        self.assertEqual(e["book_references"][0]["printed_glossary_position"], 13)

    def test_p66_compensation_and_change_keep_original_and_prior_senses(self):
        v = json.loads((D / "entries_bayna_print66_20261212.json").read_text())["entries"][6]
        self.assertEqual(v["arabic"], U.normalize("NFC", "بَدَّلَ"))
        self.assertEqual(v["examples_ar"][1], U.normalize("NFC", "وَإِذَا شِئْنَا بَدَّلْنَا أَمْثَالَهُمْ تَبْدِيلًا."))
        e = next(e for e in json.loads((D / "entries_nouns_education_20261025.json").read_text())["entries"]
                 if e["id"] == "ind_noun_education_20261025_141")
        self.assertIn("عِوَضٌ", e["meaning_ar"])
        self.assertIn(U.normalize("NFC", "النَّحْوِ"), e["additional_meanings_ar"][0])
        self.assertEqual(e["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])

    def test_p66_final_five_preserve_verse_boundaries_and_form_distinctions(self):
        new = json.loads((D / "entries_bayna_print66_20261212.json").read_text())["entries"][7:12]
        self.assertEqual([x["arabic"] for x in new],
                         [U.normalize("NFC", x) for x in ("بَدَنٌ", "بَدُنَ", "بَدَنَةٌ", "بَدْوٌ", "بَدَوِيٌّ")])
        self.assertEqual([x["example_evidence"].count("printed_source_example") for x in new], [2, 1, 2, 1, 0])
        for e, i, snippet in (
            (new[0], 1, "فَالْيَوْمَ نُنَجِّيكَ بِبَدَنِكَ لِتَكُونَ لِمَنْ خَلْفَكَ آيَةً."),
            (new[2], 1, "وَالْبُدْنَ جَعَلْنَاهَا لَكُمْ مِنْ شَعَائِرِ اللَّهِ."),
            (new[3], 0, "وَجَاءَ بِكُمْ مِنَ الْبَدْوِ."),
        ):
            self.assertEqual(e["examples_ar"][i], U.normalize("NFC", snippet))
