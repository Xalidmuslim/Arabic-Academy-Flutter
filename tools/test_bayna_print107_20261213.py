import unittest
from tools.test_bayna_print88_20261212 import N, get

class Printed107Test(unittest.TestCase):
    def test_funeral_vocalizations_and_distinct_side_card(self):
        funeral = get("entries_bayna_textbook_v4u11_20261211.json", "bayna_textbook_v4u11_015")
        self.assertEqual(N(funeral["arabic"]), N("جَنَازَةٌ"))
        self.assertEqual(funeral["source_provenance"]["printed_headword"], N("جِنَازَةٌ"))
        junub = get("entries_bayna_textbook_v4u10_20261211.json", "bayna_textbook_v4u10_015")
        self.assertEqual(junub["source_provenance"]["quran_reference"], "5:6")
        side = get("entries_bayna_textbook_v3u02_20261210.json", "bayna_textbook_v3u02_019")
        self.assertNotEqual(side.get("source_provenance", {}).get("printed_page"), 107)

    def test_collectives_and_quote_limits(self):
        f = "entries_bayna_print107_20261213.json"
        reg = get(f, "bayna_print107_20261213_002")
        self.assertEqual(reg["source_provenance"]["printed_page"], 107)
        soldier = get(f, "bayna_print107_20261213_014")
        band = get(f, "bayna_print107_20261213_013")
        self.assertEqual(band["source_provenance"]["cross_reference"], N("جُنْدِيٌّ"))
        self.assertEqual(soldier["source_provenance"]["quran_reference"], "36:75")
        jinni = get(f, "bayna_print107_20261213_020")
        self.assertEqual(jinni["source_provenance"]["quran_references"], ["55:33", "51:56"])
        self.assertTrue(jinni["examples_ar"][0].endswith(N("فَانْفُذُوا")))
