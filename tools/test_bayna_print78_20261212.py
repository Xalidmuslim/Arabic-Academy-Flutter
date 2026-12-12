import json
from pathlib import Path
import unittest
import unicodedata as U

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

def read(f, i):
    return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)

class Printed78Test(unittest.TestCase):
    def test_right_opening_preserves_the_printed_plural_and_distinguishes_causation(self):
        new = "entries_bayna_print78_20261212.json"
        a = read("entries_editorial_health_anatomy_20261027.json", "editorial_health_anatomy_20261027_181")
        b, c, d, e = (read(new, f"bayna_print78_20261212_{i:03d}") for i in range(2, 6))
        for r in (a, b, c, d, e):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (78, 82))
        self.assertEqual(a["source_provenance"]["cross_reference"], N("حَصَّنَ"))
        self.assertIn(N("لَازِمٌ"), b["grammar"][0])
        self.assertEqual(c["source_provenance"]["cross_reference"], N("حَطَّمَ"))
        self.assertEqual(d["arabic"], N("تُحَفٌ"))
        self.assertEqual(d["source_provenance"]["cross_reference"], e["arabic"])
        self.assertNotEqual(d["id"], e["id"])
        self.assertIn(N("مِنَ التُّحَفِ"), e["examples_ar"][0])

    def test_right_middle_keeps_causation_and_control_roles_separate(self):
        a = read("entries_advanced_verbs_20261025.json", "l4independent_20261025_b_035")
        b = read("entries_level2_13_14.json", "l2u14_021")
        c = read("entries_bayna_textbook_v3u07_20261210.json", "bayna_textbook_v3u07_013")
        d = read("entries_bayna_print78_20261212.json", "bayna_print78_20261212_009")
        for r in (a, b, c, d):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (78, 82))
        self.assertIn(N("مَا كُنْتُ أَخْشَاهُ"), a["examples_ar"][0])
        self.assertEqual(b["source_provenance"]["cross_reference"], N("حَقَّقَ"))
        self.assertEqual(c["source_provenance"]["cross_reference"], d["arabic"])
        self.assertNotEqual(c["arabic"], d["arabic"])
        self.assertIn(N("عَنْ بُعْدٍ"), d["examples_ar"][1])

    def test_right_lower_separates_cross_references_and_printed_paraphrase(self):
        a = read("entries.json", "l2u01_017")
        b = read("entries_bayna_textbook_v3u10_20261210.json", "bayna_textbook_v3u10_018")
        c = read("entries_bayna_print78_20261212.json", "bayna_print78_20261212_012")
        for r in (a, b, c):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (78, 82))
        self.assertEqual(a["source_provenance"]["cross_reference"], N("حَلَّلَ"))
        self.assertEqual(b["source_provenance"]["cross_reference"], N("حَمَّلَ"))
        self.assertEqual(a["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(b["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(c["example_evidence"], ["printed_source_example"])
        self.assertIn("https://sunnah.com/bukhari:3", c["sources"])
        self.assertIn(N("وَلَا تُنْسَبُ بِتَمَامِهَا إِلَى الْحَدِيثِ"), c["usage_note_ar"])
