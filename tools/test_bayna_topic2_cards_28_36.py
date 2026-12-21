import json
import unittest
from pathlib import Path
from unicodedata import normalize


class Topic2Cards28To36(unittest.TestCase):
    def test_existing_words_and_example_scope(self):
        names = ["entries.json", "entries_level2_11_12.json"]
        rows = {r["id"]: r for f in names for r in json.loads(
            (Path("assets/data") / f).read_text())["entries"]}
        ids = ["l1u2_027", "l1u6_021", "l1u7_029", "demo31", "l2u11_007",
               "l1u2_031", "l1u2_028", "l1u2_029"]
        n = lambda s: normalize("NFC", s)
        for pos, k in zip([28, 29, 30, 31, 32, 34, 35, 36], ids):
            r = rows[k]
            self.assertNotIn(" ", r["arabic"])
            self.assertTrue(any(x.get("printed_glossary_position") == pos and
                (x["book"], x["chapter"]) == (1, 2) for x in r["book_references"]))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
            if k == "l1u2_031":
                original = r["examples_ar"].index(n("هَيَّا بِنَا إِلَى الْمَسْجِدِ."))
                self.assertEqual(r["example_evidence"][original], "printed_textbook_lesson_example")
            elif k == "l1u7_029":
                original = r["examples_ar"].index(n("سَعِيدٌ فِي الْغُرْفَةِ يَقْرَأُ الْقُرْآنَ."))
                self.assertEqual(r["example_evidence"][original], "printed_textbook_lesson_example")
            elif k == "demo31":
                original = r["examples_ar"].index(n("سَعِيدٌ فِي الْغُرْفَةِ يَقْرَأُ الْقُرْآنَ."))
                self.assertEqual(r["example_evidence"][original], "printed_textbook_lesson_example")
            elif k == "l1u2_028":
                original = r["examples_ar"].index(n("سَعِيدَةُ فِي الْمُصَلَّى تُصَلِّي."))
                self.assertEqual(r["example_evidence"][original], "printed_textbook_lesson_example")
                editorial = r["examples_ar"].index(n("فَرَشْتُ الْمُصَلَّى ثُمَّ صَلَّيْتُ عَلَيْهِ."))
                self.assertEqual(r["example_evidence"][editorial], "editorial_example_i3rab_reviewed")
            else:
                self.assertEqual(r["example_evidence"][-1], "printed_textbook_lesson_example")
        self.assertIn(n("غُرْفَتَيْنِ"), " ".join(rows[ids[0]]["grammar"]))
        self.assertIn(n("١١٤ سُورَةً وَ٣٠ جُزْءًا"), rows[ids[4]]["examples_ar"][-2])
        self.assertIn(n("مُصَلَّيَيْنِ"), " ".join(rows[ids[6]]["grammar"]))
        self.assertIn(n("عِطَافٌ"), rows[ids[7]]["synonyms"][0])
