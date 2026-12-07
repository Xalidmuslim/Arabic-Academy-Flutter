"""Do not duplicate the inherited noun and verb while adding the last two records."""
import json
import unittest
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda text: unicodedata.normalize("NFC", text)


def get(file, key):
    return next(r for r in json.loads((ROOT / ("entries_" + file + ".json")).read_text())["entries"] if r["id"] == key)


class BaynaPrint53RightEndTest(unittest.TestCase):
    def test_quote_limits_and_existing_article_ids(self):
        right_path = ROOT / "entries_bayna_print53_20261207.json"
        new_rows = json.loads(right_path.read_text())["entries"]
        self.assertEqual([e["arabic"] for e in new_rows[5:7]], ["اِقْتَادَ", "اِقْتَتَلَ"])
        self.assertIn(N("﴿فَوَجَدَ فِيهَا رَجُلَيْنِ يَقْتَتِلَانِ﴾"), new_rows[6]["examples_ar"])
        canon = get("level4_draft_13_14", "l4u13_017")
        self.assertEqual(canon["book_reference"]["chapter"], 13)
        others = [get("advanced_research_editing_20261025", "l4independent_20261025_a_027"),
                  get("advanced_expression_20261025", "editorial_expression_20261025_002"),
                  get("nouns_education_20261025", "ind_noun_education_20261025_038")]
        for n in [canon, *others]:
            self.assertEqual(n["arabic"], "اِقْتِبَاسٌ")
            self.assertEqual(n["source_provenance"]["printed_page"], 53)
            self.assertEqual(n["source_provenance"]["cross_reference"], "اقْتَبَسَ")
            self.assertEqual(n["examples_ar"], canon["examples_ar"])
        self.assertEqual(len(canon["examples_ar"]), 4)
        v = get("verbs_learning_20261025", "editorial_verbs_learning_20261025_059")
        self.assertTrue(v["examples_ar"][1].endswith("نَقْتَبِسْ مِنْ نُورِكُمْ﴾"))
        self.assertIn("اِقْتَبَسَ الْبَاحِثُ جُمْلَةً مِنَ الْمَرْجِعِ.", v["examples_ar"])
