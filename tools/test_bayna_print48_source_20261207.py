import json
from pathlib import Path
import unittest


class Print48(unittest.TestCase):
    p = Path("assets/data")
    name = "entries_bayna_print48_20261207.json"

    def rows(self, name):
        return json.loads((self.p / name).read_text())["entries"]

    def test_opening_preserves_school_and_existing_id(self):
        self.assertIn(str(self.p / self.name), json.loads((self.p / "corpus_manifest.json").read_text())["files"])
        self.assertEqual([e["arabic"] for e in self.rows(self.name)[:3]], ["اِسْتَمَالَ", "اِسْتِمْتَاعٌ", "اِسْتَمَدَّ"])
        e = next(e for e in self.rows("entries_nouns_community_20261025.json") if e["id"] == "ind_noun_community_20261026_062")
        self.assertIn("اسْتِئْمَارَة", " ".join(e["grammar"]))
        self.assertIn("اسْتِمَارَاتٌ", " ".join(e["grammar"]))
        self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (48,52))
        self.assertEqual(e["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])
        e = next(e for e in self.rows("entries.json") if e["id"] == "l2u02_033")
        self.assertEqual(e["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])
        self.assertIn("إِلَى مَكَّةَ", e["examples_ar"][0])

    def test_middle_distinguishes_printed_and_editorial_examples(self):
        rows = self.rows(self.name)[3:6]
        self.assertEqual([e["arabic"] for e in rows], ["اِسْتَمَرَّ", "اِسْتِمْرَارٌ", "اِسْتَمْسَكَ"])
        self.assertEqual(rows[0]["example_evidence"].count("printed_source_example"), 3)
        self.assertIn("الذَّاهِبِ", rows[0]["usage_note_ar"])
        self.assertEqual(rows[1]["source_provenance"]["cross_reference"], "اسْتَمَرَّ")
        self.assertEqual(rows[2]["examples_ar"][1], "﴿فَقَدِ اسْتَمْسَكَ بِالْعُرْوَةِ الْوُثْقَى لَا انْفِصَامَ لَهَا﴾")
        for fn, ident in (("entries.json", "level1_topic1_033"), ("entries_verbs_learning_20261025.json", "editorial_verbs_learning_20261025_040")):
            e = next(x for x in self.rows(fn) if x["id"]==ident)
            self.assertEqual(e["source_provenance"]["printed_page"],48)
            self.assertEqual(e["example_evidence"].count("printed_source_example"),3)
        legacy = next(x for x in self.rows("entries.json") if x["id"] == "level1_topic1_033")
        self.assertIn(legacy["book_reference"], legacy["book_references"])
        ref, = (r for r in legacy["book_references"] if
                (r.get("book"), r.get("part"), r.get("chapter"), r.get("index")) == (2, 1, 3, 49))
        self.assertEqual(ref["source_type"], "print_textbook_index_position")
        self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 3, 49))
        self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                          ref["printed_lesson_page"], ref["pdf_lesson_page"]), (7, 228, 55, 83))
        self.assertEqual(legacy["book_reference"]["index"], 33)

    def test_right_tail_preserves_two_existing_inference_cards(self):
        e = self.rows(self.name)[6]
        self.assertEqual(e["arabic"], "اِسْتَمْهَلَ")
        self.assertEqual(e["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])
        for fn, ident in (("entries_advanced_verbs_20261025.json", "l4independent_20261025_b_002"), ("entries_verbs_learning_20261025.json", "editorial_verbs_learning_20261025_062")):
            e = next(x for x in self.rows(fn) if x["id"] == ident)
            self.assertEqual(e["source_provenance"]["printed_page"], 48)
            self.assertEqual(e["examples_ar"][0], "يَسْتَنْبِطُ الطُّلَّابُ قَوَاعِدَ اللُّغَةِ دُونَ صُعُوبَةٍ.")
            self.assertEqual(e["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])

    def test_left_opening_distinguishes_inference_aid_depletion_and_inhaling(self):
        rows = self.rows(self.name)[7:10]
        self.assertEqual([e["arabic"] for e in rows], ["اِسْتَنْجَدَ", "اِسْتَنْزَفَ", "اِسْتَنْشَقَ"])
        self.assertIn("بِرِجَالِ الْأَمْنِ", rows[0]["examples_ar"][0])
        self.assertEqual(rows[2]["example_evidence"].count("printed_source_example"), 2)
        for fn, ident, n in [
            ("entries.json","l2u05_041",1),
            ("entries_verbs_learning_20261025.json","editorial_verbs_learning_20261025_069",1),
            ("entries_level4_draft_03_04.json","l4draft04_020",0),
            ("entries_level4_draft_11_12.json","l4u11_012",0),
        ]:
            e = next(x for x in self.rows(fn) if x["id"] == ident)
            self.assertEqual(e["source_provenance"]["printed_page"],48)
            self.assertEqual(e["example_evidence"].count("printed_source_example"),n)

    def test_left_tail_preserves_quran_reading_and_previous_id(self):
        rows = self.rows(self.name)[10:14]
        self.assertEqual([e["arabic"] for e in rows], ["اِسْتَنْفَرَ", "اِسْتَنْكَفَ", "اِسْتَهَانَ", "اِسْتَهْتَرَ"])
        self.assertEqual(rows[0]["examples_ar"][0],"﴿كَأَنَّهُمْ حُمُرٌ مُسْتَنْفِرَةٌ فَرَّتْ مِنْ قَسْوَرَةٍ﴾")
        self.assertEqual(rows[0]["source_provenance"]["printed_examples_omitted"],1)
        self.assertTrue(rows[1]["examples_ar"][1].endswith("فَسَيَحْشُرُهُمْ إِلَيْهِ جَمِيعًا﴾"))
        self.assertIn("لَا يُسْتَهَانُ بِهِ",rows[2]["examples_ar"][1])
        e=next(x for x in self.rows("entries_advanced_verbs_20261025.json") if x["id"] == "l4independent_20261025_b_041")
        self.assertEqual(e["source_provenance"]["printed_page"],48)
        self.assertEqual(e["example_evidence"],["printed_source_example","editorial_example_i3rab_reviewed"])
