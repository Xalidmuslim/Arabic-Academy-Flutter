import json
from pathlib import Path
import unittest
import unicodedata

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: unicodedata.normalize("NFC", s)


class Printed84Test(unittest.TestCase):
    def test_right_opening_preserves_the_printed_excerpts_and_same_textbook_ids(self):
        rows = json.loads((D / "entries_bayna_print84_20261212.json").read_text())["entries"]
        noun, expose = rows[:2]
        self.assertEqual(N(noun["arabic"]), N("تَعْذِيبٌ"))
        self.assertEqual(noun["source_provenance"]["cross_reference"], N("عَذَّبَ"))
        self.assertEqual(expose["examples_ar"][1], N("عِنْدَ إِشَارَةِ الْمُرُورِ تَعَرَّضَ لِحَادِثٍ أَلِيمٍ."))
        def row(file, entry_id):
            return next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
        identify_noun = row("entries_bayna_textbook_v4u13_20261212.json", "bayna_textbook_v4u13_016")
        identify = row("entries_bayna_textbook_v4u06_20261211.json", "bayna_textbook_v4u06_010")
        self.assertEqual(identify_noun["source_provenance"]["cross_reference"], N("تَعَرَّفَ"))
        self.assertEqual(identify["examples_ar"][1], N("تَعَرَّفْ إِلَى اللَّهِ فِي الرَّخَاءِ يَعْرِفْكَ فِي الشِّدَّةِ."))
        self.assertEqual(identify["source_provenance"]["hadith_examples_status"], "printed_excerpt_verified_against_al_nawawi_other_transmission")
        self.assertTrue(identify["book_references"])

    def test_right_middle_preserves_the_declined_verb_and_two_distinct_difficulty_forms(self):
        rows = json.loads((D / "entries_bayna_print84_20261212.json").read_text())["entries"]
        strip, difficulty, difficult = rows[2:5]
        self.assertEqual([N(r["arabic"]) for r in rows[2:5]], list(map(N, ["تَعَرَّى", "تَعَسُّرٌ", "تَعَسَّرَ"])))
        self.assertEqual(strip["examples_ar"][1], N("تَعَرَّتِ الْأَشْجَارُ مِنْ أَوْرَاقِهَا وَالْأَرْضُ مِنْ تُرْبَتِهَا الْخِصْبَةِ."))
        self.assertEqual(difficulty["source_provenance"]["cross_reference"], N("تَعَسَّرَ"))
        self.assertEqual(difficulty["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(difficult["examples_ar"][0], N("كَانَتِ الْحَيَاةُ سَهْلَةً فِي الْمَاضِي، لَكِنَّهَا تَعَسَّرَتِ الْآنَ."))
        base = json.loads((D / "entries_advanced_research_editing_20261025.json").read_text())["entries"]
        definition = next(r for r in base if r["id"] == "l4independent_20261025_a_045")
        self.assertTrue(definition["book_references"])
        self.assertEqual(definition["source_provenance"]["cross_reference"], N("عَرَّفَ"))

    def test_right_ending_keeps_three_examples_and_the_cross_column_continuation(self):
        rows = json.loads((D / "entries_bayna_print84_20261212.json").read_text())["entries"]
        self.assertEqual(N(rows[5]["arabic"]), N("تَعَسَّفَ"))
        def row(file, entry_id):
            return next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
        cease = row("entries_bayna_textbook_v4u06_20261211.json", "bayna_textbook_v4u06_011")
        cause_difficulty = row("entries_bayna_textbook_v3u12_20261210.json", "bayna_textbook_v3u12_018")
        attach = row("entries_bayna_textbook_v4u08_20261211.json", "bayna_textbook_v4u08_019")
        self.assertEqual(cease["example_evidence"][:3], ["printed_source_example"] * 3)
        self.assertEqual(cause_difficulty["source_provenance"]["cross_reference"], N("عَقَّدَ"))
        self.assertEqual(attach["examples_ar"][:3], list(map(N, [
            "تَعَلَّقَ بِحَبْلٍ حَتَّى لَا يَجْرِفَهُ السَّيْلُ.",
            "تَعَلَّقَ الزَّوْجُ بِزَوْجَتِهِ.",
            "نَاقَشَ الْمُدَرِّسُونَ كُلَّ مَا يَتَعَلَّقُ بِالِاخْتِبَارَاتِ.",
        ])))
        self.assertTrue(attach["source_provenance"]["examples_continue_in_left_column"])
        self.assertTrue(attach["book_references"])

    def test_left_opening_does_not_count_the_previous_article_and_preserves_four_ids(self):
        def row(file, entry_id):
            return next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
        for file, entry_id, cross_ref in [
            ("entries.json", "l2u05_013", "تَعَلَّمَ"),
            ("entries_bayna_textbook_v3u05_20261210.json", "bayna_textbook_v3u05_011", "عَلَّقَ"),
            ("entries.json", "l2u05_012", "عَلَّمَ"),
        ]:
            with self.subTest(entry_id=entry_id):
                article = row(file, entry_id)
                self.assertEqual(article["source_provenance"]["cross_reference"], N(cross_ref))
                self.assertTrue(article["book_references"])
                self.assertNotIn("printed_source_example", article["example_evidence"])
        learned = row("entries.json", "demo32")
        self.assertEqual(learned["examples_ar"][0], N("تَعَلَّمْتُ اللُّغَةَ الْعَرَبِيَّةَ فِي الْمَدْرَسَةِ."))
        self.assertEqual(learned["examples_ar"][1], N("تَعَلُّمُ اللُّغَةِ الْعَرَبِيَّةِ جُزْءٌ مِنَ الدِّينِ."))
        self.assertTrue(learned["book_references"])

    def test_left_middle_keeps_two_appointment_forms_and_the_habit_examples(self):
        rows = json.loads((D / "entries_bayna_print84_20261212.json").read_text())["entries"]
        habit, appoint = rows[6:8]
        self.assertEqual(N(habit["arabic"]), N("تَعَوَّدَ"))
        self.assertEqual(habit["examples_ar"][1], N("تَعَوَّدَ الصَّغِيرُ الْأَكْلَ بِالْيَمِينِ."))
        self.assertEqual(N(appoint["arabic"]), N("تَعَيَّنَ"))
        self.assertEqual(appoint["examples_ar"][1], N("تَعَيَّنَ أَخِي مُوَظَّفًا فِي الْحُكُومَةِ."))
        base = json.loads((D / "entries_bayna_textbook_v3u06_20261210.json").read_text())["entries"]
        appointment = next(r for r in base if r["id"] == "bayna_textbook_v3u06_017")
        self.assertEqual(appointment["source_provenance"]["cross_reference"], N("عَيَّنَ"))
        self.assertTrue(appointment["book_references"])

    def test_left_ending_keeps_all_six_positions_and_distinguishes_cross_references(self):
        rows = json.loads((D / 'entries_bayna_print84_20261212.json').read_text())['entries']
        self.assertEqual(list(map(lambda r: N(r['arabic']), rows[8:])), list(map(N, ['تَغَاضَى', 'تَغْرِيدٌ', 'تَغَطْرَسَ', 'تَغَلُّبٌ', 'تَغَلْغُلٌ'])))
        for r, ref in zip(rows[9::2], ['غَرَّدَ', 'تَغَلَّبَ']):
            self.assertEqual(r['source_provenance']['cross_reference'], N(ref))
            self.assertNotIn('printed_source_example', r['example_evidence'])
        self.assertEqual(rows[-1]['source_provenance']['cross_reference'], N('تَغَلْغَلَ'))
        v = next(r for r in json.loads((D / 'entries_bayna_textbook_v4u02_20261211.json').read_text())['entries'] if r['id'] == 'bayna_textbook_v4u02_027')
        self.assertEqual(v['example_evidence'][:2], ['printed_source_example'] * 2)
        self.assertEqual(v['examples_ar'][0], N('تَغَلَّبَ الْفَرِيقُ الْأَبْيَضُ عَلَى الْفَرِيقِ الْأَحْمَرِ وَنَالَ الْكَأْسَ.'))
        self.assertEqual(v['book_references'][0]['printed_glossary_position'], 27)
