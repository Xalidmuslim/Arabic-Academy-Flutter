import json
from pathlib import Path
import unicodedata as U
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

class PrintedPage72Test(unittest.TestCase):
    def test_opening_records_three_witnesses_and_separates_cross_references(self):
        def read(f, i):
            return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)
        b = read("entries_bayna_print72_20261212.json", "bayna_print72_20261212_001")
        v = read("entries_bayna_textbook_v4u12_20261212.json", "bayna_textbook_v4u12_013")
        l = read("entries_bayna_textbook_v2u05_20261210.json", "bayna_textbook_v2u05_013")
        self.assertEqual(v["example_evidence"][:3], ["printed_source_example"] * 3)
        self.assertIn(N("بَلَاءً حَسَنًا."), v["examples_ar"][0])
        for z, head in [(b, "بُلْبُل"), (l, "بَلَد")]:
            self.assertEqual(z["source_provenance"]["cross_reference"], N(head))
            self.assertEqual(z["source_provenance"]["pdf_page"], 76)
            self.assertTrue(all(x == "editorial_example_i3rab_reviewed" for x in z["example_evidence"]))

    def test_middle_retains_partial_vocalization_and_the_sufficiency_sense(self):
        def read(f, i):
            return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)
        p = read("entries_bayna_textbook_v2u16_20261210.json", "bayna_textbook_v2u16_016")
        t = read("entries_practical_crafts_20261025.json", "editorial_crafts_20261025_020")
        r = read("entries_nouns_community_20261025.json", "ind_noun_community_20261026_164")
        self.assertEqual(p["source_provenance"]["printed_headword"], N("بلاسْتيك"))
        self.assertFalse(p["source_provenance"]["printed_initial_vowel_marked"])
        self.assertTrue(all(x == "editorial_example_i3rab_reviewed" for x in t["example_evidence"]))
        self.assertIn(N("فِي هَذَا الْأَمْرِ بَلَاغٌ."), r["examples_ar"])
        self.assertIn(N("مَا عَلَى الرَّسُولِ إِلَّا الْبَلَاغُ."), r["examples_ar"])

    def test_right_column_ends_with_the_country_entry_and_pins_quote_boundaries(self):
        def read(f, i):
            return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)
        a = json.loads((D / "entries_bayna_print72_20261212.json").read_text())["entries"]
        self.assertEqual([x["arabic"] for x in a[1:4]], [N(x) for x in ("بَلَايِينُ","بُلْبُلٌ","بَلَحٌ")])
        self.assertEqual(a[1]["source_provenance"]["cross_reference"],N("بِلْيُون"))
        r = read("entries_level2_07_08.json","l2u07_028")
        b = read("entries.json","level1_topic1_006")
        self.assertIn(N("الْمَعَانِي وَالْبَيَانُ وَالْبَدِيعُ"),r["additional_meanings_ar"][0])
        self.assertEqual(b["example_evidence"][:2],["printed_source_example"]*2)
        self.assertEqual(b["examples_ar"][0],N("رَبِّ اجْعَلْ هَٰذَا الْبَلَدَ آمِنًا."))
        self.assertEqual(b["examples_ar"][1],N("لَا يَغُرَّنَّكَ تَقَلُّبُ الَّذِينَ كَفَرُوا فِي الْبِلَادِ."))

    def test_left_opening_distinguishes_three_verbs_with_shared_letters(self):
        def read(f, i):
            return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)
        a = json.loads((D / "entries_bayna_print72_20261212.json").read_text())["entries"]
        self.assertEqual([x["arabic"] for x in a[4:7]], [N(x) for x in ("بُلْدَانٌ","بَلُغَ","بَلَّغَ")])
        r = read("entries_bayna_textbook_v2u05_20261210.json","bayna_textbook_v2u05_014")
        d = read("entries_level2_11_12.json","l2u12_023")
        self.assertEqual(r["source_provenance"]["printed_inflection"],N("يَبْلُغُ بُلُوغًا"))
        self.assertEqual(r["examples_ar"][0],N("فَإِذَا بَلَغْنَ أَجَلَهُنَّ."))
        self.assertEqual(d["source_provenance"]["cross_reference"],N("بَلَغَ"))
        self.assertTrue(all(x == "editorial_example_i3rab_reviewed" for x in d["example_evidence"]))

    def test_middle_of_left_column_keeps_response_particle_and_old_verb_separate(self):
        def read(f, i):
            return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)
        y = read("entries_bayna_print72_20261212.json","bayna_print72_20261212_008")
        d = read("entries_practical_textiles_20261025.json","editorial_textiles_20261025_070")
        e = read("entries_bayna_textbook_v4u08_20261211.json","bayna_textbook_v4u08_016")
        c = read("entries.json","l1u9_020")
        self.assertEqual(y["arabic"],"بَلَى")
        self.assertEqual(y["examples_ar"][0],N("أَلَسْتُ بِرَبِّكُمْ قَالُوا بَلَى."))
        self.assertEqual(d["source_provenance"]["printed_inflection"],N("يَبْلَى بَلَاءً"))
        self.assertIn(N("بِلًى"),d["grammar"][0])
        self.assertEqual(e["source_provenance"]["cross_reference"],N("بَلُغَ"))
        self.assertEqual(c["examples_ar"][0],N("أُرِيدُ كِيلًا مِنَ الْبُنِّ."))

    def test_left_closing_keeps_grammatical_building_and_two_clause_senses_separate(self):
        def read(f, i):
            return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)
        b = read("entries_level4_draft_07_08.json","l4draft07_027")
        n = read("entries_bayna_print72_20261212.json","bayna_print72_20261212_009")
        d = read("entries_bayna_print72_20261212.json","bayna_print72_20261212_010")
        self.assertIn(N("فِي النَّحْوِ"),b["meaning_ar"])
        self.assertEqual(b["source_provenance"]["cross_reference"],N("بَنَى"))
        self.assertIn(N("التَّشْيِيدِ"),b["source_provenance"]["print_sense"])
        self.assertEqual(n["examples_ar"][0],N("بَلَى قَادِرِينَ عَلَى أَنْ نُسَوِّيَ بَنَانَهُ."))
        self.assertEqual(d["examples_ar"][1],N("ارْفَعُوا الْبُنُودَ عَالِيَةً."))
