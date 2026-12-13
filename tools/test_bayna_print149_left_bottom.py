import json
from pathlib import Path
import unittest
from unicodedata import normalize


def get(file, wanted):
    p = Path("assets/data") / file
    return next(row for row in json.loads(p.read_text())["entries"] if row["id"] == wanted)


class BaynaPrint149LeftBottomTest(unittest.TestCase):
    def test_dream_and_sight_are_separate_and_keep_exact_verse_endpoint(self):
        old = get("entries_level3_07_08.json", "l3u07_007")
        new = get("entries_bayna_print149_left_bottom_20261213.json", "bayna_print149_20261213_014")
        self.assertEqual(old["arabic"], "رُؤْيَا")
        self.assertEqual(new["arabic"], "رُؤْيَةٌ")
        self.assertEqual(old["source_provenance"]["quran_reference"], "48:27")
        self.assertEqual(old["examples_ar"][0], normalize("NFC", "لَقَدْ صَدَقَ اللَّهُ رَسُولَهُ الرُّؤْيَا بِالْحَقِّ."))
        self.assertEqual(new["source_provenance"]["cross_reference"], "رَأَى")

    def test_president_keeps_id_and_cross_page_adjective_sense(self):
        row = get("entries.json", "l2u06_017")
        proof = row["source_provenance"]
        self.assertEqual(proof["printed_page"], 149)
        self.assertEqual(proof["continuation_printed_page"], 150)
        self.assertEqual(proof["continuation_pdf_page"], 154)
        self.assertIn(normalize("NFC", "أَسَاسِيٌّ أَوْ مُهِمٌّ"), row["additional_meanings_ar"][0])
        self.assertEqual(row["book_reference"]["index"], 17)
