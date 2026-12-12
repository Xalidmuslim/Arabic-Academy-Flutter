import json
from pathlib import Path
import unittest
import unicodedata

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: unicodedata.normalize("NFC", s)


class Printed82Test(unittest.TestCase):
    def test_right_opening_preserves_the_two_printed_examples_and_both_cross_references(self):
        rows = json.loads((D / "entries_bayna_print82_20261212.json").read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows[:2]], list(map(N, ["تَشَاجَرَ", "تَشَبَّثَ"])))
        self.assertEqual(rows[0]["examples_ar"], list(map(N, [
            "وَقَعَ خِلَافٌ بَيْنَ الشَّرِيكَيْنِ فَتَشَاجَرَا.",
            "لَا تَتَشَاجَرْ مَعَ أَخِيكَ وَابْحَثْ لَهُ عَنْ عُذْرٍ.",
        ])))
        self.assertEqual(rows[1]["examples_ar"][0], N("تَشَبَّثَ الطِّفْلُ بِثِيَابِ أُمِّهِ عِنْدَ خُرُوجِهَا مِنَ الْمَنْزِلِ."))
        for file, entry_id, cross_ref in [
            ("entries_nouns_sports_recreation_20261026.json", "editorial_sports_20261026_025", "شَجَّعَ"),
            ("entries_level4_draft_05_06.json", "l4draft06_001", "شَرَّعَ"),
        ]:
            with self.subTest(entry_id=entry_id):
                row = next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
                self.assertEqual(row["source_provenance"]["cross_reference"], N(cross_ref))
                self.assertEqual(row["source_provenance"]["pdf_page"], 86)
                self.assertNotIn("printed_source_example", row["example_evidence"])
        base = json.loads((D / "entries_advanced_verbs_20261025.json").read_text())["entries"]
        branch = next(r for r in base if r["id"] == "l4independent_20261025_b_025")
        self.assertEqual(branch["examples_ar"][0], N("تَشَعَّبَتْ بِنَا الطُّرُقُ فَلَا نَدْرِي فِي أَيِّهَا نَسِيرُ."))

    def test_right_middle_distinguishes_adjoining_nouns_and_verbs(self):
        rows = json.loads((D / "entries_bayna_print82_20261212.json").read_text())["entries"]
        operating, cramp, contract, desertify = rows[2:6]
        self.assertEqual([x["arabic"] for x in rows[2:6]], list(map(N, ["تَشْغِيلٌ", "تَشَنُّجٌ", "تَشَنَّجَ", "تَصَحَّرَ"])))
        self.assertEqual(operating["source_provenance"]["cross_reference"], N("شَغَّلَ"))
        self.assertEqual(cramp["source_provenance"]["cross_reference"], N("تَشَنَّجَ"))
        self.assertEqual(cramp["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(contract["examples_ar"][0], N("إِذَا فَقَدَ الْإِنْسَانُ الْمَاءَ مُدَّةً طَوِيلَةً تَحْدُثُ لَهُ تَشَنُّجَاتٌ."))
        self.assertEqual(desertify["examples_ar"][1], N("أَصْبَحَ التَّصَحُّرُ ظَاهِرَةً مُتَكَرِّرَةً فِي شَمَالِ إِفْرِيقِيَا وَوَسَطِهَا."))
        base = json.loads((D / "entries_level2_15_16.json").read_text())["entries"]
        desertification = next(r for r in base if r["id"] == "l2u15_024")
        self.assertEqual(desertification["source_provenance"]["cross_reference"], N("تَصَحَّرَ"))
        self.assertEqual(desertification["book_references"][0]["printed_glossary_position"], 18)
        self.assertIn("https://www.unccd.int/sites/default/files/2022-02/UNCCD_Convention_text_ARA.pdf#page=4", desertification["sources"])

    def test_right_ending_and_left_opening_keep_quranic_senses_and_distinct_homographs(self):
        rows = json.loads((D / "entries_bayna_print82_20261212.json").read_text())["entries"]
        confront = rows[6]
        self.assertEqual(confront["arabic"], N("تَصَدَّى"))
        self.assertEqual(confront["examples_ar"][1], N("تَصَدَّى ابْنُ تَيْمِيَّةَ لِأَفْكَارِ أَهْلِ الْبِدَعِ."))
        def row(file, entry_id):
            return next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
        charity = row("entries_level2_11_12.json", "l2u11_030")
        self.assertTrue(charity["book_references"])
        self.assertEqual(charity["examples_ar"][1:4], list(map(N, [
            "﴿فَأَوْفِ لَنَا الْكَيْلَ وَتَصَدَّقْ عَلَيْنَا إِنَّ اللَّهَ يَجْزِي الْمُتَصَدِّقِينَ﴾",
            "﴿فَمَنْ تَصَدَّقَ بِهِ فَهُوَ كَفَّارَةٌ لَهُ﴾",
            "﴿وَدِيَةٌ مُسَلَّمَةٌ إِلَى أَهْلِهِ إِلَّا أَنْ يَصَّدَّقُوا﴾",
        ])))
        self.assertTrue(charity["source_provenance"]["last_example_continues_in_left_column"])
        typo = row("entries_advanced_research_editing_20261025.json", "l4independent_20261025_a_040")
        self.assertEqual(typo["source_provenance"]["cross_reference"], N("صَحَّفَ"))
        noun = row("entries_rights_procedures_20261025.json", "editorial_procedures_20261025_031")
        verb = row("entries_bayna_textbook_v3u12_20261210.json", "bayna_textbook_v3u12_016")
        self.assertEqual(N(noun["arabic"]), N("تَصَرُّفٌ"))
        self.assertEqual(N(verb["arabic"]), N("تَصَرَّفَ"))
        self.assertEqual(noun["source_provenance"]["cross_reference"], N("تَصَرَّفَ"))
        self.assertEqual(verb["examples_ar"][1], N("تَصَرَّفَتْ مِيَاهُ الْأَمْطَارِ بِبُطْءٍ."))

    def test_left_middle_preserves_two_readings_and_both_printed_quran_excerpts(self):
        rows = json.loads((D / "entries_bayna_print82_20261212.json").read_text())["entries"]
        diminish, entreat = rows[7:9]
        self.assertEqual(N(diminish["arabic"]), N("تَضَاءَلَ"))
        self.assertIn(N("زَادَ"), diminish["antonyms"][0])
        self.assertEqual(entreat["examples_ar"][1:], list(map(N, [
            "﴿فَلَوْلَا إِذْ جَاءَهُمْ بَأْسُنَا تَضَرَّعُوا﴾",
            "﴿ادْعُوا رَبَّكُمْ تَضَرُّعًا وَخُفْيَةً﴾",
        ])))
        base = json.loads((D / "entries.json").read_text())["entries"]
        imagine = next(r for r in base if r["id"] == "l2u02_036")
        imagery = next(r for r in base if r["id"] == "l2u02_021")
        self.assertTrue(imagery["book_references"])
        self.assertEqual(imagery["source_provenance"]["cross_reference"], N("صَوَّرَ"))
        self.assertEqual(imagery["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(imagine["examples_ar"][0], N("طَلَبَتْ مِنِّي الشُّرْطَةُ تَصَوُّرَ الْحَادِثِ وَحِكَايَتَهُ لَهُمْ."))

    def test_left_ending_keeps_both_governments_and_printed_case_examples(self):
        rows = json.loads((D / "entries_bayna_print82_20261212.json").read_text())["entries"]
        agree, intrude = rows[9:11]
        self.assertEqual(N(agree["arabic"]), N("تَطَابَقَ"))
        self.assertEqual(intrude["examples_ar"][0], N("لَمْ نَدْعُ هَذَا الرَّجُلَ؛ وَلَكِنَّهُ تَطَفَّلَ وَدَخَلَ الْمَنْزِلَ."))
        def row(file, entry_id):
            return next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
        include = row("entries_bayna_textbook_v4u09_20261211.json", "bayna_textbook_v4u09_012")
        apply = row("entries_daily_education_20261025.json", "editorial_daily_education_20261025_077")
        look = row("entries_level2_11_12.json", "l2u12_031")
        self.assertEqual(include["examples_ar"][:2], list(map(N, [
            "يَتَضَمَّنُ الْكِتَابُ عِشْرِينَ فَصْلًا.",
            "هَلْ يَتَضَمَّنُ الْحَفْلُ كَلِمَاتٍ وَجَوَائِزَ؟",
        ])))
        self.assertEqual(apply["source_provenance"]["cross_reference"], N("طَبَّقَ"))
        self.assertEqual(look["examples_ar"][:2], list(map(N, [
            "أَخَذَ الشُّرْطِيُّ يَتَطَلَّعُ فِي وُجُوهِ الْمُتَّهَمِينَ.",
            "أَتَطَلَّعُ إِلَى رُؤْيَةِ صَدِيقِي فِي الْعُطْلَةِ.",
        ])))
        self.assertTrue(look["book_references"])
