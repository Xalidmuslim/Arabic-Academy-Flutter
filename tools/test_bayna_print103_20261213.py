import json
from pathlib import Path
import unittest
from tools.test_bayna_print88_20261212 import N, get

class Printed103Test(unittest.TestCase):
    def test_right_keeps_same_spelling_combined_and_printed_nominative(self):
        f = "entries_bayna_print103_20261213.json"
        surgery = get("entries_nouns_health_20261025.json", "ind_noun_health_20261025_095")
        self.assertEqual(surgery["source_provenance"]["printed_positions"], ["right-1", "right-2"])
        self.assertTrue(any(N("فَرْعٌ مِنَ الطِّبِّ") in x for x in surgery["additional_meanings_ar"]))
        wound = get("entries_nouns_health_20261025.json", "ind_noun_health_20261025_028")
        self.assertEqual(wound["source_provenance"]["printed_quran_reading"], "nominative")
        self.assertIn(N("وَالْجُرُوحُ قِصَاصٌ"), wound["examples_ar"])
        science = get(f, "bayna_print103_20261213_009")
        self.assertEqual(science["arabic"], N("الْجَرْحُ وَالتَّعْدِيلُ"))
        legacy = get("entries_level3_03_04.json", "l3u04_015")
        self.assertNotEqual(legacy.get("source_provenance", {}).get("printed_page"), 103)
        for file, ident in [("entries.json","l2u01_023"),("entries_nouns_health_20261025.json","ind_noun_health_20261025_090")]:
            germ = get(file, ident)
            self.assertEqual(germ["source_provenance"]["printed_plural"], N("جَرَاثِيمُ"))
        self.assertIn("assets/data/" + f, json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])

    def test_left_keeps_printed_form_separate_from_independently_verified_variation(self):
        verb = get("entries_verbs_nature_20261025.json", "editorial_verbs_nature_20261025_076")
        self.assertIn(N("يَجْرِفُ"), verb["grammar"][0])
        self.assertIn(N("يَجْرُفُ"), verb["grammar"][0])
        run = get("entries_verbs_nature_20261025.json", "editorial_verbs_nature_20261025_004")
        running = get("entries.json","l2u02_026")
        self.assertEqual(run["source_provenance"]["quran_reference"], "36:38")
        self.assertEqual(running["source_provenance"]["cross_reference"], N("جَرَى"))
        self.assertEqual(get("entries.json", "l2u01_015")["source_provenance"]["printed_plurals"], [N("جُرَعٌ"), N("جُرْعَاتٌ")])
