import unittest
from tools.test_bayna_print88_20261212 import N, get

class Printed110Test(unittest.TestCase):
    def test_hot_and_perplexed_remain_distinct(self):
        hot = get("entries.json", "l1u10_012")
        lost = get("entries_bayna_print110_20261213.json", "bayna_print110_20261213_013")
        self.assertEqual(N(hot["arabic"]), N("حَارٌّ"))
        self.assertEqual(N(lost["arabic"]), N("حَارَ"))
        self.assertEqual(lost["source_provenance"]["printed_verb_forms"], [N("يَحَارُ"), N("حَيْرَةً")])
        self.assertEqual(lost["source_provenance"]["quran_reference"], "6:71")

    def test_compound_ordinal_and_guard_collective(self):
        f = "entries_bayna_print110_20261213.json"
        ordinal = get(f, "bayna_print110_20261213_010")
        self.assertEqual(N(ordinal["arabic"]), N("حَادِيَ عَشَرَ"))
        guard = get(f, "bayna_print110_20261213_015")
        self.assertIn(N("حَرَسًا شَدِيدًا"), guard["examples_ar"][0])
        self.assertEqual(guard["source_provenance"]["quran_reference"], "72:8")
