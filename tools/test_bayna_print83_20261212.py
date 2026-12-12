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

    def test_right_middle_preserves_distinct_noun_and_verb_and_the_printed_boundary(self):
        def row(file, entry_id):
            return next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
        contrast = row("entries_bayna_textbook_v4u01_20261210.json", "bayna_textbook_v4u01_024")
        noun = row("entries_level4_draft_15_16.json", "l4u16_002")
        verb = row("entries.json", "ch1_46")
        self.assertEqual(N(noun["arabic"]), N("تَعَارُفٌ"))
        self.assertEqual(N(verb["arabic"]), N("تَعَارَفَ"))
        self.assertEqual(noun["source_provenance"]["cross_reference"], N("تَعَارَفَ"))
        self.assertTrue(contrast["book_references"])
        self.assertEqual(verb["examples_ar"][1], N("﴿كَأَنْ لَمْ يَلْبَثُوا إِلَّا سَاعَةً مِنَ النَّهَارِ يَتَعَارَفُونَ بَيْنَهُمْ﴾"))

    def test_right_ending_keeps_the_imperative_distinct_from_the_past(self):
        rows = json.loads((D / "entries_bayna_print83_20261212.json").read_text())["entries"]
        fight, come = rows[1:3]
        self.assertEqual(N(fight["arabic"]), N("تَعَارَكَ"))
        self.assertEqual(N(come["arabic"]), N("تَعَالَ"))
        self.assertTrue(all(N(f) in come["grammar"][0] for f in ["تَعَالَيْ", "تَعَالَيَا", "تَعَالَوْا", "تَعَالَيْنَ"]))
        self.assertEqual(come["examples_ar"][0], N("﴿قُلْ يَا أَهْلَ الْكِتَابِ تَعَالَوْا إِلَى كَلِمَةٍ سَوَاءٍ بَيْنَنَا وَبَيْنَكُمْ﴾"))
        base = json.loads((D / "entries_bayna_textbook_v3u16_20261208.json").read_text())["entries"]
        elevated = next(r for r in base if r["id"] == "bayna_textbook_v3u16_020")
        self.assertTrue(elevated["book_references"])
        self.assertEqual(N(elevated["arabic"]), N("تَعَالَى"))
        self.assertEqual(elevated["examples_ar"][1], N("﴿تَعَالَى اللَّهُ عَمَّا يُشْرِكُونَ﴾"))

    def test_left_opening_distinguishes_nouns_verbs_and_two_cooperation_forms(self):
        rows = json.loads((D / "entries_bayna_print83_20261212.json").read_text())["entries"]
        tired = rows[3]
        self.assertEqual(N(tired["arabic"]), N("تَعِبَ"))
        self.assertEqual(tired["examples_ar"][1], N("وَقَعَ الرَّجُلُ مَرِيضًا بِسَبَبِ التَّعَبِ."))
        def row(file, entry_id):
            return next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
        co_op = row("entries.json", "l2u02_039")
        self.assertTrue(co_op["book_references"])
        self.assertEqual(co_op["examples_ar"][0], N("﴿وَتَعَاوَنُوا عَلَى الْبِرِّ وَالتَّقْوَى وَلَا تَعَاوَنُوا عَلَى الْإِثْمِ وَالْعُدْوَانِ﴾"))
        for file, entry_id, cross_ref in [
            ("entries.json", "l2u03_017", "تَعَاوَنَ"),
            ("entries_level3_07_08.json", "l3u07_012", "تَعِبَ"),
        ]:
            with self.subTest(entry_id=entry_id):
                noun = row(file, entry_id)
                self.assertEqual(noun["source_provenance"]["cross_reference"], N(cross_ref))
                self.assertEqual(noun["example_evidence"], ["editorial_example_i3rab_reviewed"])

    def test_left_middle_distinguishes_printed_paraphrase_and_reused_quran_phrase(self):
        rows = json.loads((D / "entries_bayna_print83_20261212.json").read_text())["entries"]
        worship = rows[4]
        self.assertEqual(N(worship["arabic"]), N("تَعَبَّدَ"))
        self.assertEqual(worship["examples_ar"][0], N("كَانَ الرَّسُولُ ﷺ يَتَعَبَّدُ فِي غَارِ حِرَاءَ عَلَى الْحَنِيفِيَّةِ."))
        self.assertEqual(worship["source_provenance"]["hadith_examples_status"], "printed_paraphrase_distinguished_from_bukhari_3")
        base = json.loads((D / "entries_level2_07_08.json").read_text())["entries"]
        expression = next(r for r in base if r["id"] == "l2u07_018")
        self.assertEqual(expression["source_provenance"]["quran_excerpt_shared_verses"], ["3:185", "21:35", "29:57"])
        self.assertEqual(expression["examples_ar"][0], N("الْأَعْمَالُ بِالنِّيَّاتِ."))
        self.assertEqual(expression["examples_ar"][1], N("﴿كُلُّ نَفْسٍ ذَائِقَةُ الْمَوْتِ﴾"))

    def test_left_ending_keeps_the_printed_boundary_and_distinct_governments(self):
        rows = json.loads((D / "entries_bayna_print83_20261212.json").read_text())["entries"]
        multiply, impossible = rows[5:7]
        self.assertEqual(N(multiply["arabic"]), N("تَعَدَّدَ"))
        self.assertEqual(impossible["examples_ar"][0], N("يَتَعَذَّرُ عَلَيْنَا تَسَلُّقُ سِلْسِلَةِ الْجِبَالِ."))
        base = json.loads((D / "entries_bayna_textbook_v3u13_20261210.json").read_text())["entries"]
        exceed = next(r for r in base if r["id"] == "bayna_textbook_v3u13_019")
        self.assertTrue(exceed["book_references"])
        self.assertEqual(exceed["examples_ar"][2], N("﴿وَمَنْ يَتَعَدَّ حُدُودَ اللَّهِ فَقَدْ ظَلَمَ نَفْسَهُ﴾"))
