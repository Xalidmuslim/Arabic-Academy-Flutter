import unittest
from test_bayna_print125_20261213 import all_rows, n


class Print146RightAudit(unittest.TestCase):
    def test_exact_five_headwords_and_their_sources(self):
        rows = [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 146
                and e["source_provenance"].get("print_column") == "right"]
        self.assertEqual(len(rows), 5)
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in rows},
                         set(map(n, "ذِئْبٌ ذَابَ ذَاتُ ذَاتِيٌّ ذَاقَ".split())))
        for e in rows:
            self.assertEqual(e["source_provenance"]["pdf_page"], 150)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_citations_and_melt_vs_dissolve(self):
        ids = {e["id"]: e for e in all_rows()}
        wolf = ids["bayna_print146_20261213_001"]
        self.assertEqual(wolf["source_provenance"]["quran_reference"], "12:13")
        self.assertIn(n("وَأَخَافُ أَنْ يَأْكُلَهُ الذِّئْبُ."), wolf["examples_ar"])
        owner = ids["bayna_textbook_v2u03_024"]
        self.assertEqual(owner["source_provenance"]["hadith_reference"], "Sahih al-Bukhari 1423")
        self.assertIn(n("وَرَجُلٌ دَعَتْهُ امْرَأَةٌ ذَاتُ مَنْصِبٍ وَجَمَالٍ."), owner["examples_ar"])
        taste = ids["bayna_textbook_v2u14_029"]
        self.assertEqual(taste["source_provenance"]["quran_reference"], "32:20")
        self.assertIn(n("وَقِيلَ لَهُمْ ذُوقُوا عَذَابَ النَّارِ الَّذِي كُنْتُمْ بِهِ تُكَذِّبُونَ."), taste["examples_ar"])
        melts = ids["editorial_verbs_nature_20261025_030"]
        self.assertIn(n("ذَابَ الْجَلِيدُ فَصَارَ مَاءً."), melts["examples_ar"])
        self.assertIn(n("ذَابَ السُّكَّرُ فِي الْمَاءِ."), melts["examples_ar"])
        self.assertTrue(any("جُزَيْئَاتُهُ" in t for t in melts["additional_meanings_ar"]))
