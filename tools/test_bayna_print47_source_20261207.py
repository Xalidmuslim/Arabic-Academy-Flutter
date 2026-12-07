import json
from pathlib import Path
import unittest


class Print47(unittest.TestCase):
    p = Path("assets/data")
    name = "entries_bayna_print47_20261207.json"

    def rows(self, filename):
        return json.loads((self.p / filename).read_text())["entries"]

    def test_right_opening_does_not_insert_duplicate_cards(self):
        self.assertIn(str(self.p / self.name), json.loads((self.p / "corpus_manifest.json").read_text())["files"])
        rows = self.rows(self.name)[:2]
        self.assertEqual([e["arabic"] for e in rows], ["اِسْتَقَامَ", "اِسْتَقْبَحَ"])
        self.assertEqual(rows[0]["examples_ar"][1], "﴿وَأَلَّوِ اسْتَقَامُوا عَلَى الطَّرِيقَةِ لَأَسْقَيْنَاهُمْ مَاءً غَدَقًا﴾")
        self.assertEqual(rows[0]["example_evidence"].count("printed_source_example"), 3)
        for fn, key in [
            ("entries_daily_travel_20261025.json", "editorial_daily_travel_20261025_047"),
            ("entries_nouns_community_20261025.json", "ind_noun_community_20261026_127"),
        ]:
            e = next(x for x in self.rows(fn) if x["id"] == key)
            self.assertEqual(e["source_provenance"]["cross_reference"], "اسْتَقْبَلَ")
            self.assertEqual(e["example_evidence"].count("printed_source_example"), 0)

    def test_welcoming_and_facing_are_separate_senses(self):
        e = next(x for x in self.rows("entries_verbs_social_20261025.json") if x["id"] == "editorial_verbs_social_20261025_005")
        self.assertEqual(e["source_provenance"]["printed_page"], 47)
        self.assertEqual(e["examples_ar"][0], "اسْتَقْبَلَ الْوَزِيرُ ضُيُوفَهُ فِي الْمَطَارِ.")
        self.assertIn("اتَّجَهَ", e["additional_meanings_ar"][0])
        self.assertNotIn("اسْتِقْدَام", " ".join(e["grammar"]))
