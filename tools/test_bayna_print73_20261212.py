import json
from pathlib import Path
import unicodedata as U
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

class PrintedPage73Test(unittest.TestCase):
    def test_right_opening_preserves_the_printed_contexts_and_new_headwords(self):
        def read(f,i):
            return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)
        a = json.loads((D / "entries_bayna_print73_20261212.json").read_text())["entries"]
        self.assertEqual([x["arabic"] for x in a[:3]], [N(x) for x in ("بُنْدُقِيَّةٌ","بَنْكٌ","بُنُودٌ")])
        self.assertEqual(a[2]["source_provenance"]["cross_reference"], N("بَنْد"))
        self.assertTrue(all(x["source_provenance"]["pdf_page"] == 77 for x in a[:3]))
        b = read("entries.json","l2u04_046")
        self.assertEqual(b["source_provenance"]["printed_inflection"], N("يَبْنِي بِنَاءً"))
        self.assertEqual(b["example_evidence"][:2],["printed_source_example"]*2)
        self.assertTrue(b["examples_ar"][1].endswith(N("مَسْجِدَ قُبَاءَ.")))
        p = read("entries_bayna_textbook_v3u13_20261210.json","bayna_textbook_v3u13_014")
        self.assertEqual(p["source_provenance"]["printed_page"],73)
        self.assertEqual(p["example_evidence"][0],"printed_source_example")

    def test_right_closing_marks_the_spice_vowel_as_open_and_preserves_quote_bounds(self):
        def read(f,i):
            return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)
        b = read("entries_daily_food_20261025.json","editorial_daily_food_20261025_047")
        z = read("entries_bayna_textbook_v3u10_20261210.json","bayna_textbook_v3u10_016")
        h = read("entries_bayna_print73_20261212.json","bayna_print73_20261212_004")
        self.assertEqual(b["arabic"],N("بَهَارٌ"))
        self.assertEqual(b["source_provenance"]["printed_headword"],N("بُهَارٌ"))
        self.assertTrue(b["visual_verification"]["status"].endswith("variant_open"))
        self.assertEqual(z["examples_ar"][0],N("أُحِلَّتْ لَكُمْ بَهِيمَةُ الْأَنْعَامِ."))
        self.assertEqual(h["example_evidence"],["editorial_example_i3rab_reviewed"])

    def test_left_opening_preserves_the_printed_boundary_and_polysemy(self):
        def read(f,i):
            return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)
        b = read("entries.json","demo1")
        e = read("entries_level2_09_10.json","l2u10_018")
        h = read("entries_level3_01_02.json","l3u01_014")
        u = read("entries_bayna_textbook_v3u14_20261207.json","bayna_textbook_v3u14_018")
        self.assertIn(N("جُزْءٌ مِنَ الشِّعْرِ يَتَكَوَّنُ مِنْ شَطْرَيْنِ."), b["additional_meanings_ar"])
        self.assertEqual(b["examples_ar"][1],N("فِي بُيُوتٍ أَذِنَ اللَّهُ أَنْ تُرْفَعَ."))
        self.assertEqual(e["examples_ar"][0],N("تَجِبُ الْمُحَافَظَةُ عَلَى الْبِيئَةِ."))
        self.assertEqual(h["examples_ar"][0],N("إِنَّ مِنَ الْبَيَانِ لَسِحْرًا."))
        self.assertEqual(u["example_evidence"][0],"printed_source_example")

    def test_left_closing_separates_homographs_and_keeps_printed_variant_and_bounds(self):
        def read(f,i):
            return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)
        b = read("entries_adjectives_material_20261025.json","ind_adjective_material_20261025_062")
        e = read("entries_bayna_print73_20261212.json","bayna_print73_20261212_005")
        s = read("entries_bayna_textbook_v2u01_20261209.json","bayna_textbook_v2u01_016")
        h = read("entries_bayna_textbook_v2u02_20261209.json","bayna_textbook_v2u02_017")
        self.assertEqual(b["source_provenance"]["printed_headword"],N("بَيْضِيٌّ"))
        self.assertEqual(b["source_provenance"]["printed_alternate_headword"],N("بَيْضَوِيٌّ"))
        self.assertEqual(e["examples_ar"][0],N("أَكَلْتُ فِي وَجْبَةِ الْإِفْطَارِ بَيْضًا مَسْلُوقًا."))
        self.assertTrue(s["examples_ar"][0].endswith(N("وَحَرَّمَ الرِّبَا.")))
        self.assertEqual(h["source_provenance"]["cross_reference"],N("بَيْت"))
