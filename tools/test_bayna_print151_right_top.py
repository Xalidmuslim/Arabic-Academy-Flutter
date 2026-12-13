import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path("assets/data")


def get(file, id_):
    return next(e for e in json.loads((D / file).read_text())["entries"] if e["id"] == id_)


class BaynaPrint151RightTopTest(unittest.TestCase):
    def test_contentment_keeps_defective_forms_and_parallel_excerpt(self):
        row = get("entries_bayna_print151_right_top_20261213.json", "bayna_print151_20261213_001")
        self.assertEqual(row["arabic"], "رَاضٍ")
        self.assertIn("رَاضِيًا", row["grammar"][0])
        self.assertEqual(row["source_provenance"]["parallel_quran_reference"], "101:7")
        self.assertEqual(row["examples_ar"][1], "فَهُوَ فِي عِيشَةٍ رَاضِيَةٍ.")

    def test_shepherd_and_observing_keep_book_links_and_independent_witnesses(self):
        row = get("entries_level3_09_10.json", "l3u10_017")
        self.assertEqual(row["source_provenance"]["printed_plurals"], ["رُعَاةٌ", "رِعَاءٌ"])
        self.assertEqual(row["source_provenance"]["hadith_reference"], "صحيح البخاري 893")
        self.assertEqual(row["examples_ar"][0], normalize("NFC", "لَا نَسْقِي حَتَّى يُصْدِرَ الرِّعَاءُ."))
        self.assertEqual(row["book_reference"]["index"], 17)
        verb = get("entries_bayna_textbook_v3u02_20261210.json", "bayna_textbook_v3u02_022")
        self.assertEqual(verb["book_reference"]["printed_glossary_position"], 22)
        self.assertIn("تُرَاعِيَ", verb["examples_ar"][0])
        self.assertEqual(verb["source_provenance"]["printed_page"], 151)
