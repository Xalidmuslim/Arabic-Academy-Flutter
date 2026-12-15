import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print246_right_20261215.json"
LEFT = "entries_bayna_print246_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    return next(e for e in read(name)["entries"] if e["id"] == identifier)


class Print246(unittest.TestCase):
    def test_inventory_and_stable_links(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("غَرَقٌ", "غَرِمَ", "غُرَمَاءُ", "غُرُورٌ", "غَرِيزَةٌ", "غَرِيمٌ", "غَزَارَةٌ", "غَزَالٌ")),
            (LEFT, "left", ("غَزُرَ", "غِزْلَانٌ", "غَزِيرٌ", "غَسَقٌ")),
        ):
            self.assertTrue(f"assets/data/{file}" in manifest, file)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (246, 251, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        x = card(RIGHT, "bayna_print246_right_20261215_590")
        self.assertEqual(x["source_provenance"]["cross_reference"], n("غَرِقَ"))
        self.assertTrue(card("entries_bayna_textbook_v2u10_20261210.json", "bayna_textbook_v2u10_035")["book_references"])

    def test_hadith_discrepancy_and_exact_excerpt(self):
        x = card("entries_bayna_textbook_v3u09_20261210.json", "bayna_textbook_v3u09_037")
        self.assertEqual(x["source_provenance"]["printed_hadith_ending_differs"], n("مَاتَ مِيتَةَ جَاهِلِيَّةٍ"))
        self.assertIn(n("مَاتَ عَلَى شُعْبَةٍ مِنْ نِفَاقٍ"), x["usage_note_ar"])
        self.assertIn("https://sunnah.com/muslim:1910", x["sources"])
        self.assertEqual(card(RIGHT,"bayna_print246_right_20261215_593")["source_provenance"]["parallel_quran_references"], ["3:185","57:20"])
        self.assertEqual(card(LEFT,"bayna_print246_left_20261215_601")["examples_ar"][1], n("أَقِمِ الصَّلَاةَ لِدُلُوكِ الشَّمْسِ إِلَى غَسَقِ اللَّيْلِ"))
        self.assertEqual(card("entries.json","l1u4_017")["examples_ar"][1], n("فَاغْسِلُوا وُجُوهَكُمْ وَأَيْدِيَكُمْ إِلَى الْمَرَافِقِ"))
