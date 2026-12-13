import json
import unittest
import unicodedata as U
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def n(s):
    return U.normalize("NFC", s)

def rows():
    m = json.loads((ROOT / "assets/data/corpus_manifest.json").read_text())
    for name in next(v for v in m.values() if isinstance(v, list)):
        for row in json.loads((ROOT / name).read_text())["entries"]:
            if row.get("source_provenance", {}).get("printed_page") == 124:
                yield row

class Print124AuditTest(unittest.TestCase):
    def test_headwords_and_page_without_counting_p123_continuation(self):
        actual = list(rows())
        heads = "حِمَايَةٌ|حَمِدَ|حَمْدُ اللَّهِ|حَمْدَلَ|حَمْرَاءُ|حَمَّلَ|حَمْلٌ|حَمَلَ|حِمْلٌ|حَمَلٌ|حَمْلَةٌ|حُمُوضَةٌ|حَمَّى|حُمَّى|حَمَى|حِمْيَةٌ|حَنَّ|حَنَانٌ|حَنَايَا"
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in actual},set(map(n,heads.split("|"))))
        for e in actual:
            self.assertEqual(e["source_provenance"]["pdf_page"],128)
            self.assertEqual(len(e["examples_ar"]),len(e["example_evidence"]))

    def test_protection_does_not_absorb_unverified_heat_homograph(self):
        actual = list(rows())
        protected = [e for e in actual if n(e["arabic"]) == n("حَمَى")]
        self.assertEqual({e["id"] for e in protected},{"l3u10_030","l2u15_031","editorial_verbs_social_20261025_032"})
        self.assertTrue(all(e["source_provenance"]["printed_column_position"] == "left:7" for e in protected))
        a = {e["source_provenance"]["printed_headword"]:e for e in actual}
        self.assertIn(n("تَحْمِيَةٌ"),a[n("حَمَّى")]["grammar"][0])
        self.assertEqual(a[n("حَمَلٌ")]["source_provenance"]["printed_plural_as_read"],n("حِمْلَان"))
        self.assertIn(n("حُمْلَانٌ"),a[n("حَمَلٌ")]["grammar"][0])

    def test_textbook_senses_are_preserved_and_examples_attributed(self):
        a = {e["source_provenance"]["printed_headword"]:e for e in rows()}
        self.assertIn(n("الْإِبِلِ"),a[n("حَنَّ")]["meaning_ar"])
        self.assertIn(n("جَمَاعَةٌ")," ".join(a[n("حَمْلَةٌ")]["additional_meanings_ar"]))
        self.assertEqual(a[n("حَمْلٌ")]["source_provenance"]["quran_reference"],"46:15; 22:2")
        self.assertEqual(a[n("حَنَايَا")]["source_provenance"]["cross_reference_printed_page"],125)
        self.assertNotIn(n("رَأْسُ الدَّوَاءِ")," ".join(a[n("حِمْيَةٌ")]["examples_ar"]))
