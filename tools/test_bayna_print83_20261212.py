import json
from pathlib import Path
import unittest
import unicodedata

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: unicodedata.normalize("NFC", s)


class Printed83Test(unittest.TestCase):
    def test_right_opening_preserves_the_printed_cross_references_and_excerpt(self):
        rows = json.loads((D / "entries_bayna_print83_20261212.json").read_text())["entries"]
        v = rows[0]
        self.assertEqual(N(v["arabic"]), N("تَطَوَّعَ"))
        self.assertEqual(v["examples_ar"][1], N("﴿وَمَنْ تَطَوَّعَ خَيْرًا فَإِنَّ اللَّهَ شَاكِرٌ عَلِيمٌ﴾"))
        self.assertEqual((v["source_provenance"]["printed_page"], v["source_provenance"]["pdf_page"]), (83, 87))
        for file, entry_id, cross_ref in [
            ("entries_editorial_culinary_20261026.json", "editorial_culinary_20261026_140", "طَهَّرَ"),
            ("entries_level2_09_10.json", "l2u09_023", "تَطَوَّرَ"),
        ]:
            with self.subTest(entry_id=entry_id):
                row = next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
                self.assertEqual(row["source_provenance"]["cross_reference"], N(cross_ref))
                self.assertNotIn("printed_source_example", row["example_evidence"])
        purified = next(r for r in json.loads((D / "entries_bayna_textbook_v2u06_20261210.json").read_text())["entries"] if r["id"] == "bayna_textbook_v2u06_019")
        self.assertTrue(purified["book_references"])
        self.assertEqual(purified["examples_ar"][0], N("اِغْتَسَلَ لِيَتَطَهَّرَ مِنَ الْجَنَابَةِ."))
