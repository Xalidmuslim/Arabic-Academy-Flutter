import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
CHUNK = "entries_bayna_print241_right_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    return next(e for e in read(name)["entries"] if e["id"] == identifier)


class Print241(unittest.TestCase):
    def test_inventory_and_exact_folio(self):
        self.assertIn(f"assets/data/{CHUNK}", read("corpus_manifest.json")["files"])
        batch = read(CHUNK)
        self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (241, 246, "right"))
        self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, ("عَيَّرَ", "عَيْشٌ", "عَيِّلٌ", "عَيَّنَ"))))
        dependent = batch["entries"][2]
        self.assertTrue(any(x.endswith("/عول") for x in dependent["sources"]))
        self.assertIn(n("عِيَالٌ"), dependent["grammar"][0])

    def test_reused_cards_and_quotation_boundaries(self):
        for chunk, identifier in (("entries.json", "l1u16_001"),
                                  ("entries_nouns_time_planning_20261026.json", "editorial_time_20261026_138")):
            entry = card(chunk, identifier)
            self.assertEqual(entry["source_provenance"]["printed_page"], 241)
            self.assertEqual(entry["example_evidence"][2], "printed_quran_excerpt")
            self.assertEqual(entry["examples_ar"][2], n("تَكُونُ لَنَا عِيدًا لِأَوَّلِنَا وَآخِرِنَا"))
        eye = card("entries_semantic_disambiguation_20261025.json", "semantic_polysemy_20261025_001")
        for idx, ref, evidence, excerpt in (
            (1, "12:84", "printed_quran_excerpt", "وَابْيَضَّتْ عَيْنَاهُ مِنَ الْحُزْنِ"),
            (3, "83:28", "printed_quran_full_verse", "عَيْنًا يَشْرَبُ بِهَا الْمُقَرَّبُونَ"),
            (4, "55:50", "printed_quran_full_verse", "فِيهِمَا عَيْنَانِ تَجْرِيَانِ"),
        ):
            self.assertIn(f"https://quran.com/{ref.replace(':', '/')}", eye["sources"])
            self.assertEqual(eye["examples_ar"][idx], n(excerpt))
            self.assertEqual(eye["example_evidence"][idx], evidence)
        self.assertTrue(eye["book_references"])
