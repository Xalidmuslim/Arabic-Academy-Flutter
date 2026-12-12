from tools.test_bayna_print88_20261212 import get,N
import json
from pathlib import Path
import unittest

class Printed91Test(unittest.TestCase):
    def test_right_opening_preserves_the_cross_reference_illustrations_and_links(self):
        f = "entries_bayna_print91_20261212.json"
        crocodile, hold, feign = [get(f, f"bayna_print91_20261212_{i:03d}") for i in [2,3,4]]
        rip = get("entries_bayna_textbook_v2u12_20261210.json", "bayna_textbook_v2u12_020")
        walk = get("entries.json", "l2u02_038")
        for r in [rip, crocodile, hold, feign, walk]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (91, 95))
        self.assertEqual(rip["source_provenance"]["cross_reference"], N("مَزَّقَ"))
        self.assertEqual(rip["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertTrue(rip["book_references"] and walk["book_references"])
        self.assertEqual(crocodile["source_provenance"]["printed_illustration"], "crocodile_at_water_edge")
        self.assertIn(N("الزَّوَاحِفِ"), crocodile["usage_note_ar"])
        self.assertEqual(hold["example_evidence"], ["printed_source_example"] * 2)
        self.assertEqual(feign["example_evidence"], ["printed_source_example"] * 2)
        self.assertEqual(walk["source_provenance"]["printed_illustration"], "two_people_walking_outdoors")
        self.assertIn("assets/data/" + f, json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])

    def test_right_middle_records_quran_fragment_and_distinguishes_ability_from_mastery(self):
        f = "entries_bayna_print91_20261212.json"
        stretch = get("entries_verbs_home_20261025.json", "editorial_verbs_home_20261025_004")
        reflect, ability, flatter = [get(f, f"bayna_print91_20261212_{i:03d}") for i in [7, 8, 9]]
        for r in [stretch, reflect, ability, flatter]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (91, 95))
        self.assertEqual(stretch["source_provenance"]["quran_reference"], "75:33")
        self.assertEqual(stretch["examples_ar"][2], N("ثُمَّ ذَهَبَ إِلَى أَهْلِهِ يَتَمَطَّى"))
        self.assertEqual(stretch["example_evidence"], ["printed_source_example"] * 3 + ["editorial_example_i3rab_reviewed"])
        self.assertIn(N("مِنْ رَدِّ الْعَدُوِّ"), ability["examples_ar"][0])
        self.assertIn(N("لِيَنَالَ حَظْوَةً"), flatter["examples_ar"][0])

    def test_right_ending_keeps_the_verse_and_cross_column_example(self):
        f = "entries_bayna_print91_20261212.json"
        own, fidget, slow = [get(f, f"bayna_print91_20261212_{i:03d}") for i in [10,11,13]]
        wish = get("entries_verbs_social_20261025.json", "editorial_verbs_social_20261025_051")
        for r in [own, fidget, wish, slow]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (91, 95))
        self.assertIn(N("مِنْ أَرْضِهِمْ وَتَمَلَّكُوهَا"), own["examples_ar"][0])
        self.assertIn(N("عَلَى فِرَاشِهِ مِنَ الْأَلَمِ"), fidget["examples_ar"][0])
        self.assertEqual(wish["source_provenance"]["quran_reference"], "53:24")
        self.assertEqual(wish["examples_ar"][0], N("أَمْ لِلْإِنْسَانِ مَا تَمَنَّى"))
        self.assertEqual(slow["source_provenance"]["printed_examples_span"], "right_column_end_and_left_column_top_same_page")
        self.assertIn(N("فَالطَّرِيقُ مُزْدَحِمٌ"), slow["examples_ar"][0])

    def test_left_opening_preserves_the_hadith_witness_and_school_link(self):
        f = "entries_bayna_print91_20261212.json"
        intro = get("entries_bayna_textbook_v2u05_20261210.json", "bayna_textbook_v2u05_022")
        distin = get("entries_level3_03_04.json", "l3u03_014")
        distinct, amulet = [get(f, f"bayna_print91_20261212_{i:03d}") for i in [15,16]]
        for r in [intro, distin, distinct, amulet]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (91, 95))
        self.assertIn(N("مَرْحَلَةٌ تُسَمَّى الْمَرْحَلَةَ التَّمْهِيدِيَّةَ"), intro["examples_ar"][0])
        self.assertTrue(intro["book_references"] and distin["book_references"])
        self.assertEqual(amulet["examples_ar"][0], N("مَنْ عَلَّقَ تَمِيمَةً فَقَدْ أَشْرَكَ"))
        self.assertIn("17422", amulet["source_provenance"]["hadith_reference"])
        self.assertEqual(distin["source_provenance"]["cross_reference"], N("مَيَّزَ"))

    def test_left_middle_tracks_the_exact_hadith_witness_and_leaves(self):
        f = "entries_bayna_print91_20261212.json"
        far, whisper = [get(f, f"bayna_print91_20261212_{i:03d}") for i in [18,20]]
        scatter = get("entries_verbs_nature_20261025.json", "editorial_verbs_nature_20261025_023")
        for r in [far, scatter, whisper]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (91, 95))
        self.assertIn(N("تَنَاءَتِ الْقَرْيَةُ"), far["examples_ar"][0])
        self.assertEqual(scatter["source_provenance"]["printed_illustration"], "dispersed_leaves")
        self.assertEqual(scatter["example_evidence"], ["printed_source_example"] * 2 + ["editorial_example_i3rab_reviewed"])
        self.assertEqual(whisper["examples_ar"][0], N("إِذَا كَانَ ثَلَاثَةٌ جَمِيعًا فَلَا يَتَنَاجَى اثْنَانِ دُونَ الثَّالِثِ"))
        self.assertIn("6288", whisper["source_provenance"]["hadith_reference"])

    def test_left_closing_keeps_the_verse_boundary_and_the_three_distinct_verbs(self):
        f = "entries_bayna_print91_20261212.json"
        fight, dispute, yield_right = [get(f, f"bayna_print91_20261212_{i:03d}") for i in [21,22,23]]
        for r in [fight, dispute, yield_right]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (91, 95))
        self.assertIn(N("عَلَى أَرْضِ الْمَرْعَى"), fight["examples_ar"][0])
        self.assertEqual(dispute["source_provenance"]["quran_reference"], "3:152")
        self.assertEqual(dispute["examples_ar"][2], N("حَتَّى إِذَا فَشِلْتُمْ وَتَنَازَعْتُمْ فِي الْأَمْرِ"))
        self.assertIn(N("عَنْ حُقُوقِهِ لِإِخْوَتِهِ الصِّغَارِ"), yield_right["examples_ar"][0])
