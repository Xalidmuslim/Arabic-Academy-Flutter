import unittest
from tools.test_bayna_print88_20261212 import N, get

class Printed106Test(unittest.TestCase):
    def test_calendar_months_witnesses_and_vocalized_homographs(self):
        f = "entries_bayna_print106_20261213.json"
        months = "entries_bayna_textbook_v1u16_20261209.json"
        last = get(months, "bayna_textbook_v1u16_009")
        first = get(months, "bayna_textbook_v1u16_010")
        self.assertEqual(last["source_provenance"]["hijri_calendar_sequence"], 6)
        self.assertEqual(first["source_provenance"]["hijri_calendar_sequence"], 5)
        plural = get(f, "bayna_print106_20261213_005")
        beauty = get("entries_bayna_textbook_v2u03_20261210.json", "bayna_textbook_v2u03_016")
        self.assertEqual(N(plural["arabic"]), N("جِمَالٌ"))
        self.assertEqual(N(beauty["arabic"]), N("جَمَالٌ"))
        self.assertEqual(plural["source_provenance"]["cross_reference"], N("جَمَلٌ"))
        self.assertEqual(beauty["source_provenance"]["cross_reference"], N("جَمُلَ"))
        self.assertEqual(get(f,"bayna_print106_20261213_013")["source_provenance"]["printed_verb_forms"][0], N("يُجَمِّلُ"))
        self.assertEqual(get(f,"bayna_print106_20261213_014")["source_provenance"]["printed_verb_forms"][0], N("يَجْمُلُ"))

    def test_cross_column_cross_page_and_partial_quotations(self):
        merge = get("entries.json", "l1u12_021")
        friday = get("entries.json", "l1u3_052")
        sentence = get("entries.json", "level1_topic1_029")
        prayer = get("entries_bayna_textbook_v1u14_20261209.json", "bayna_textbook_v1u14_014")
        grammar_plural = get("entries_level2_07_08.json", "l2u07_015")
        self.assertEqual(merge["source_provenance"]["quran_references"], ["104:2", "3:173"])
        self.assertIn(N("الَّذِي جَمَعَ مَالًا وَعَدَّدَهُ"), merge["examples_ar"])
        self.assertEqual(N(friday["arabic"]), N("الْجُمُعَةُ"))
        self.assertEqual(friday["source_provenance"]["printed_headword"], N("جُمُعَةٌ"))
        self.assertTrue(friday["examples_ar"][1].endswith(N("إِلَى ذِكْرِ اللَّهِ")))
        self.assertEqual(friday["source_provenance"]["quran_reference"], "62:9")
        self.assertEqual(sentence["source_provenance"]["pdf_continuation_page"], 111)
        self.assertIn(N("جُمْلَةً وَاحِدَةً"), sentence["examples_ar"][1])
        self.assertTrue(sentence["usage_note_ar"].endswith(N("كَجُمْلَةِ صِلَةِ الْمَوْصُولِ.")))
        self.assertEqual(prayer["source_provenance"]["print_type"], "accusative_masdar_prayer_use_distinct_from_plural_category")
        self.assertNotIn("source_provenance", grammar_plural)
