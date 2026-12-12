import json
from pathlib import Path
import unicodedata as U
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

class PrintedPage68Test(unittest.TestCase):
    def test_opening_keeps_distinct_barka_and_barrel_discrepancy(self):
        specs = [
            ("entries_bayna_textbook_v3u02_20261210.json","bayna_textbook_v3u02_012","بَرَكَة","بَرَكَةٌ"),
            ("entries_bayna_print68_20261212.json","bayna_print68_20261212_001","بِرْكَة","بِرْكَةٌ"),
            ("entries_bayna_textbook_v2u16_20261210.json","bayna_textbook_v2u16_015","بِرْمِيل","بَرْمِيلٌ"),
            ("entries_nouns_technology_20261025.json","ind_noun_technology_20261026_054","بَرْنَامَجٌ","بَرْنَامَجٌ"),
            ("entries_bayna_print68_20261212.json","bayna_print68_20261212_002","بُرْهَةٌ","بُرْهَةٌ"),
        ]
        for file, key, printed, ar in specs:
            e = next(e for e in json.loads((D / file).read_text())["entries"] if e["id"] == key)
            self.assertEqual(N(e["arabic"]), N(ar))
            self.assertEqual(e["source_provenance"]["printed_headword"], N(printed))
            self.assertEqual(e["source_provenance"]["pdf_page"], 72)
            self.assertEqual(e["example_evidence"].count("printed_source_example"), 1)
            if key == "bayna_textbook_v2u16_015":
                self.assertIn("وَأَرْبَعِينَ", e["additional_meanings_ar"][0])
            if key == "bayna_textbook_v3u02_012":
                self.assertTrue(e["examples_ar"][0].endswith(N("مِنَ السَّمَاءِ وَالْأَرْضِ.")))

    def test_middle_uses_proof_noun_with_distinct_masdar_and_printed_references(self):
        new = json.loads((D / "entries_bayna_print68_20261212.json").read_text())["entries"][2:5]
        self.assertEqual([x["arabic"] for x in new], ["بَرْهَنَ", "بُرُودَةٌ", "بَرِيءٌ"])
        self.assertIn("بَرْهَنَةً", new[0]["grammar"][0])
        self.assertEqual(new[0]["examples_ar"][1], "قُلْ هَاتُوا بُرْهَانَكُمْ إِنْ كُنْتُمْ صَادِقِينَ.")
        self.assertEqual(new[1]["source_provenance"]["cross_reference"], "بَرَدَ")
        self.assertEqual(new[2]["examples_ar"][0], N("أَنْتُمْ بَرِيئُونَ مِمَّا أَعْمَلُ وَأَنَا بَرِيءٌ مِمَّا تَعْمَلُونَ."))
        e = next(e for e in json.loads((D / "entries_bayna_textbook_v4u13_20261212.json").read_text())["entries"]
                 if e["id"] == "bayna_textbook_v4u13_013")
        self.assertEqual(e["source_provenance"]["cross_reference"], "بَرَزَ")
        self.assertTrue(e["book_references"])

    def test_right_closing_restores_old_postal_measure_and_garden_cross_reference(self):
        new = json.loads((D / "entries_bayna_print68_20261212.json").read_text())["entries"][5:7]
        self.assertEqual([x["arabic"] for x in new], ["بَزَغَ", "بَسَاتِينُ"])
        self.assertEqual(new[1]["source_provenance"]["cross_reference"], "بُسْتَان")
        self.assertEqual(new[1]["example_evidence"], ["editorial_example_i3rab_reviewed"])
        e = next(e for e in json.loads((D / "entries.json").read_text())["entries"] if e["id"] == "l2u04_020")
        self.assertEqual(e["source_provenance"]["pdf_page"], 72)
        self.assertIn("مَسَافَةٌ", e["additional_meanings_ar"][0])
        self.assertEqual(e["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])
        self.assertEqual(e["book_references"][0]["chapter"], 4)

    def test_left_opening_distinguishes_printed_reference_from_current_norm(self):
        new = json.loads((D / "entries_bayna_print68_20261212.json").read_text())["entries"][7:10]
        self.assertEqual([x["arabic"] for x in new], ["بِسَاطٌ","بَسَاطَةٌ","بُسُطٌ"])
        self.assertEqual(new[0]["examples_ar"][1], N("وَاللَّهُ جَعَلَ لَكُمُ الْأَرْضَ بِسَاطًا."))
        self.assertEqual(new[1]["source_provenance"]["cross_reference"], "بَسَطَ")
        self.assertIn("بَسُطَ", new[1]["grammar"][0])
        self.assertEqual(new[2]["source_provenance"]["cross_reference"], "بِسَاط")
        for file, key, title, count in (
            ("entries_nouns_environment_20261025.json","ind_noun_environment_20261026_112","بُسْتَان",1),
            ("entries_bayna_textbook_v4u11_20261211.json","bayna_textbook_v4u11_011","بَسَطَ",2),
        ):
            e = next(e for e in json.loads((D / file).read_text())["entries"] if e["id"] == key)
            self.assertEqual(e["source_provenance"]["printed_headword"], N(title))
            self.assertEqual(e["example_evidence"].count("printed_source_example"), count)

    def test_p68_peas_share_one_printed_gloss_and_biscuit_keeps_id(self):
        new = json.loads((D / "entries_bayna_print68_20261212.json").read_text())["entries"][10:12]
        self.assertEqual([x["arabic"] for x in new], [N("بِسِلَّةٌ"), "بَسْمَلَ"])
        self.assertIn(N("بَازِلَّاء"), new[0]["source_provenance"]["printed_alternate_headwords"])
        for file, key, printed, count in (
            ("entries_editorial_culinary_20261026.json","editorial_culinary_20261026_116","بِسْكَويت",0),
            ("entries_adjectives_cognition_20261025.json","ind_adjective_cognition_20261025_093","بَسِيطٌ",2),
        ):
            e = next(e for e in json.loads((D / file).read_text())["entries"] if e["id"] == key)
            self.assertEqual(e["source_provenance"]["printed_headword"], N(printed))
            self.assertEqual(e["example_evidence"].count("printed_source_example"), count)

    def test_p68_closing_keeps_verbal_refs_and_cross_page_bashar(self):
        new = json.loads((D / "entries_bayna_print68_20261212.json").read_text())["entries"][12:15]
        self.assertEqual([x["arabic"] for x in new], [N(x) for x in ("بِشَارَةٌ","بَشَاشَةٌ","بَشَّرَ")])
        self.assertEqual([x["source_provenance"].get("cross_reference") for x in new], [N("بَشَّرَ"),N("بَشَّ"),None])
        self.assertEqual(new[2]["examples_ar"][1], N("يَا زَكَرِيَّا إِنَّا نُبَشِّرُكَ بِغُلَامٍ اسْمُهُ يَحْيَى."))
        e = next(e for e in json.loads((D / "entries_bayna_textbook_v2u11_20261210.json").read_text())["entries"]
                 if e["id"] == "bayna_textbook_v2u11_016")
        self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["continued_on_printed_page"]), (68,69))
        self.assertEqual(e["example_evidence"].count("printed_source_example"), 2)
        self.assertEqual(e["examples_ar"][1], N("قَالَتْ لَهُمْ رُسُلُهُمْ إِنْ نَحْنُ إِلَّا بَشَرٌ مِثْلُكُمْ."))

    def test_p69_opening_preserves_the_skin_id_and_separates_homographs(self):
        new = json.loads((D / "entries_bayna_print69_20261212.json").read_text())["entries"][:4]
        self.assertEqual([x["arabic"] for x in new], [N(x) for x in ("بُشْرَى","بَشَرِيَّةٌ","بَصَرٌ","بَصَرِيٌّ")])
        self.assertEqual([x["source_provenance"]["printed_page"] for x in new], [69]*4)
        self.assertEqual([x["example_evidence"][0] for x in new], ["printed_source_example","editorial_example_i3rab_reviewed","printed_source_example","editorial_example_i3rab_reviewed"])
        self.assertTrue(new[0]["examples_ar"][0].endswith(N("لِكَلِمَاتِ اللَّهِ.")))
        self.assertTrue(new[2]["examples_ar"][0].startswith(N("إِنَّ السَّمْعَ")))
        skin = next(e for e in json.loads((D / "entries_editorial_health_anatomy_20261027.json").read_text())["entries"]
                    if e["id"] == "editorial_health_anatomy_20261027_100")
        self.assertEqual(skin["source_provenance"]["pdf_page"],73)
        self.assertEqual(skin["examples_ar"][0],N("عَلِيٌّ ذُو بَشَرَةٍ دَاكِنَةٍ."))

    def test_p69_right_tail_preserves_links_and_records_printed_variant(self):
        new = json.loads((D / "entries_bayna_print69_20261212.json").read_text())["entries"][4:7]
        self.assertEqual([x["arabic"] for x in new], [N(x) for x in ("بَصَقَ","بَصَمَ","بَصِيصٌ")])
        self.assertEqual(new[1]["source_provenance"]["printed_inflection"],N("يَبْصُمُ"))
        self.assertIn(N("يَبْصِمُ"),new[1]["grammar"][0])
        onion = next(e for e in json.loads((D / "entries.json").read_text())["entries"] if e["id"] == "l1u9_025")
        self.assertEqual(onion["example_evidence"].count("printed_source_example"),2)
        self.assertTrue(onion["examples_ar"][1].endswith(N("وَبَصَلِهَا.")))
        fingerprint = next(e for e in json.loads((D / "entries_level4_draft_09_10.json").read_text())["entries"] if e["id"] == "l4u09_009")
        self.assertEqual(fingerprint["source_provenance"]["printed_page"],69)
        self.assertIn(N("فَتَحَ الْهَاتِفَ بِبَصْمَتِهِ."),fingerprint["examples_ar"])

    def test_p69_left_open_separates_three_readings_and_corrects_tijara_forms(self):
        new = json.loads((D / "entries_bayna_print69_20261212.json").read_text())["entries"][7:11]
        self.assertEqual([x["arabic"] for x in new], [N(x) for x in ("بَضْعَةٌ","بُضْعٌ","بُطْءٌ","بَطَارِقَةٌ")])
        self.assertEqual([x["source_provenance"].get("printed_sense_number") for x in new], [1,2,None,None])
        num = next(e for e in json.loads((D / "entries_bayna_textbook_v3u02_20261210.json").read_text())["entries"]
                   if e["id"] == "bayna_textbook_v3u02_013")
        self.assertEqual(num["source_provenance"]["printed_sense_number"],3)
        self.assertTrue(num["examples_ar"][0].endswith(N("بِضْعَ سِنِينَ.")))
        plural = next(e for e in json.loads((D / "entries_nouns_transport_20261025.json").read_text())["entries"]
                      if e["id"] == "ind_noun_transport_20261026_082")
        self.assertEqual(plural["source_provenance"]["printed_page"],69)
        goods = next(e for e in json.loads((D / "entries_daily_society_20261025.json").read_text())["entries"]
                     if e["id"] == "editorial_daily_society_20261025_039")
        self.assertEqual(goods["arabic"],N("بِضَاعَةٌ"))
        self.assertIn(N("هَٰذِهِ بِضَاعَتُنَا رُدَّتْ إِلَيْنَا."),goods["examples_ar"])

    def test_p69_left_closing_keeps_paired_names_and_only_attested_examples(self):
        new = json.loads((D / "entries_bayna_print69_20261212.json").read_text())["entries"][11]
        self.assertEqual(new["source_provenance"]["parallel_printed_headword"],N("بَطَاطِس"))
        self.assertEqual(new["example_evidence"],["editorial_example_i3rab_reviewed"]*2)
        for file,key,printed in (
            ("entries_daily_travel_20261025.json","editorial_daily_travel_20261025_026","بِطَاقَة"),
            ("entries_nouns_community_20261025.json","ind_noun_community_20261026_038","بِطَالَة"),
            ("entries_level3_07_08.json","l3u07_026","بَطَّانِيَّة"),
        ):
            e = next(e for e in json.loads((D / file).read_text())["entries"] if e["id"] == key)
            self.assertEqual(e["source_provenance"]["printed_headword"],N(printed))
            self.assertEqual(e["source_provenance"]["printed_page"],69)
            if key == "l3u07_026":
                self.assertEqual(e["example_evidence"],["editorial_example_i3rab_reviewed"]*2)
