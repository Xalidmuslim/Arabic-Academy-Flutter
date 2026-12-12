import unittest
from tools.test_bayna_print88_20261212 import N, get

class Printed105Test(unittest.TestCase):
    def test_right_distinguishes_vocalized_homographs_and_keeps_stable_ids(self):
        f = "entries_bayna_print105_20261213.json"
        silt = get(f, "bayna_print105_20261213_003")
        polishing = get(f, "bayna_print105_20261213_107")
        leaving = get("entries_bayna_textbook_v3u13_20261210.json", "bayna_textbook_v3u13_025")
        harshness = get("entries_bayna_textbook_v4u12_20261212.json", "bayna_textbook_v4u12_015")
        self.assertEqual(N(silt["arabic"]), N("جُفَاءٌ"))
        self.assertEqual(silt["source_provenance"]["quran_reference"], "13:17")
        self.assertEqual(N(harshness["arabic"]), N("جَفَاءٌ"))
        self.assertNotIn("source_provenance", harshness)
        self.assertEqual(N(polishing["arabic"]), N("جِلَاءٌ"))
        self.assertEqual(N(leaving["arabic"]), N("جَلَاءٌ"))
        self.assertEqual(leaving["source_provenance"]["quran_reference"], "59:3")
        self.assertTrue(leaving["meaning_ar"].startswith(N("وُضُوحُ")))
        self.assertTrue(leaving["additional_meanings_ar"][0].startswith(N("خُرُوجُ")))
        self.assertEqual(leaving["source_provenance"]["printed_position"], polishing["source_provenance"]["printed_position"])
        self.assertIn(N("شَرَحَ الْمُعَلِّمُ الْقَاعِدَةَ بِجَلَاءٍ."), leaving["examples_ar"])
        for path, entry_id in [
            ("entries_nouns_health_20261025.json", "ind_noun_health_20261025_048"),
            ("entries_level3_13_14.json", "l3u14_024"),
            ("entries_level4_draft_11_12.json", "l4u11_023"),
            ("entries_level2_15_16.json", "l2u15_022"),
        ]:
            entry = get(path, entry_id)
            self.assertEqual(entry["source_provenance"]["cross_reference"], N("جَفَّ"))
            self.assertEqual(entry["source_provenance"]["pdf_page"], 109)

    def test_left_distinguishes_hadith_extent_and_next_page_continuation(self):
        f = "entries_bayna_print105_20261213.json"
        sit = get("entries.json", "l1u3_041")
        skin = get("entries_bayna_textbook_v3u14_20261207.json", "bayna_textbook_v3u14_032")
        inorganic = get(f, "bayna_print105_20261213_021")
        companion = get("entries_bayna_textbook_v4u12_20261212.json", "bayna_textbook_v4u12_016")
        name = get(f, "bayna_print105_20261213_020")
        self.assertEqual(skin["source_provenance"]["quran_reference"], "22:20")
        self.assertEqual(sit["source_provenance"]["printed_hadith_status"], "opening_shared_with_bukhari_printed_continuation_abbreviated_and_varies")
        self.assertIn(N("إِيَّاكُمْ وَالْجُلُوسَ عَلَى الطُّرُقَاتِ"), sit["examples_ar"])
        self.assertEqual(inorganic["source_provenance"]["pdf_continuation_page"], 110)
        self.assertEqual(companion["source_provenance"]["printed_plural"], N("جُلَسَاءُ"))
        self.assertEqual(name["source_provenance"]["independent_religious_note"], "enumeration_in_tirmidhi_3507_disputed_distinguished_from_quranic_wording")
