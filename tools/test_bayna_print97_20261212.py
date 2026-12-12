import json
from pathlib import Path
import unittest

from tools.test_bayna_print88_20261212 import N, get

class Printed97Test(unittest.TestCase):
    def test_right_uses_numbered_witnesses_and_same_page_column_continuation(self):
        f = "entries_bayna_print97_20261212.json"
        talk = get("entries_adjectives_character_20261025.json", "ind_adjective_character_20261025_063")
        wealth = get("entries_level2_13_14.json", "l2u13_013")
        soil = get("entries_bayna_textbook_v3u10_20261210.json", "bayna_textbook_v3u10_019")
        food, snake, fox, match = [get(f, f"bayna_print97_20261212_{i:03d}") for i in (4,5,6,7)]
        culture = get("entries.json", "l1u7_007")
        hole = get("entries_practical_crafts_20261025.json", "editorial_crafts_20261025_072")
        for r in (talk, wealth, soil, food, snake, fox, match, culture, hole):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (97,101))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
        self.assertEqual(soil["source_provenance"]["quran_reference"], "20:6")
        self.assertEqual(soil["book_references"][0]["printed_glossary_position"], 19)
        self.assertEqual(snake["source_provenance"]["quran_references"], ["7:107","26:32"])
        self.assertEqual(hole["source_provenance"]["printed_plurals"], [N(w) for w in ("ثُقُوبٌ","أَثْقُبٌ","أَثْقَابٌ")])
        self.assertTrue(hole["source_provenance"]["printed_example_crosses_column"])
        self.assertEqual(hole["examples_ar"][0], N("فِي الْإِبْرَةِ ثُقْبٌ يَدْخُلُ مِنْ خِلَالِهِ الْخَيْطُ."))
        self.assertNotEqual(match["meaning_ar"], hole["meaning_ar"])
        self.assertIn("assets/data/" + f, json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])

    def test_left_quran_forms_join_curriculum_without_losing_existing_names(self):
        names = [
            ("entries_level3_03_04.json", "l3u04_012"),
            ("entries_adjectives_material_20261025.json", "ind_adjective_material_20261025_020"),
            ("entries.json", "l1u3_049"),
            ("entries_bayna_textbook_v1u1_20261208.json","bayna_textbook_v1u1_013"),
            ("entries_bayna_textbook_v1u14_20261209.json","bayna_textbook_v1u14_010"),
            ("entries_bayna_textbook_v1u9_20261209.json","bayna_textbook_v1u9_013"),
            ("entries.json", "l1u3_019"),
            ("entries_bayna_print97_20261212.json", "bayna_print97_20261212_017"),
            ("entries_level3_13_14.json", "l3u14_010"),
        ]
        rows = [get(*pair) for pair in names]
        for row in rows:
            self.assertEqual((row["source_provenance"]["printed_page"], row["source_provenance"]["pdf_page"]), (97,101))
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
        self.assertIn(N("ثِقَاتٍ"), rows[0]["grammar"][0])
        self.assertEqual(rows[2]["arabic"], N("الثُّلَاثَاءُ"))
        self.assertEqual(rows[3]["source_provenance"]["quran_reference"], "4:171")
        self.assertTrue(rows[3]["examples_ar"][0].endswith(N("انْتَهُوا")))
        self.assertEqual(rows[4]["book_references"][0]["printed_glossary_position"], 10)
        self.assertEqual(rows[5]["source_provenance"]["quran_reference"], "46:15")
        self.assertEqual(rows[6]["book_references"][0]["printed_glossary_position"], 15)
        self.assertEqual(rows[7]["source_provenance"]["quran_reference"], "4:12")
