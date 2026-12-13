import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path("assets/data")
NEW = "entries_bayna_print151_left_bottom_20261213.json"


def rows(file):
    return {e["id"]: e for e in json.loads((D / file).read_text())["entries"]}


class BaynaPrint151LeftBottomTest(unittest.TestCase):
    def test_existing_noun_and_new_particle_are_not_merged(self):
        title = rows("entries_bayna_textbook_v2u13_20261210.json")["bayna_textbook_v2u13_019"]
        particle = rows(NEW)["bayna_print151_20261213_017"]
        self.assertEqual(normalize("NFC", title["arabic"]), normalize("NFC", "رَبٌّ"))
        self.assertEqual(particle["arabic"], normalize("NFC", "رُبَّ"))
        self.assertEqual(title["book_reference"]["printed_glossary_position"], 19)
        self.assertEqual(title["source_provenance"]["quran_reference"], "1:2")
        self.assertIn(normalize("NFC", "التَّكْثِيرَ"), particle["meaning_ar"])
        self.assertTrue(all(x == "editorial_example_i3rab_reviewed" for x in particle["example_evidence"]))

    def test_existing_profit_has_cross_page_example_and_old_links(self):
        row = rows("entries.json")["l2u06_022"]
        self.assertEqual(row["source_provenance"]["printed_page"], 151)
        self.assertEqual(row["source_provenance"]["continuation_printed_page"], 152)
        self.assertEqual(row["book_references"][1]["printed_glossary_position"], 21)
        self.assertTrue(row["examples_ar"][0].endswith(normalize("NFC", "فَكَانَ الرِّبْحُ خَمْسَةَ دَنَانِيرَ.")))

    def test_banner_witness_and_narrator_definite_form(self):
        banner = rows(NEW)["bayna_print151_20261213_015"]
        self.assertEqual(banner["source_provenance"]["hadith_wording_witness"], "لسان العرب، مادة ريا")
        self.assertTrue(banner["examples_ar"][0].startswith(normalize("NFC", "سَأُعْطِي الرَّايَةَ غَدًا رَجُلًا")))
        narrator = rows("entries_level3_03_04.json")["l3u04_006"]
        self.assertEqual(narrator["source_provenance"]["printed_definite_form"], normalize("NFC", "الرَّاوِي"))
        self.assertEqual(narrator["example_evidence"][0], "printed_source_example")
