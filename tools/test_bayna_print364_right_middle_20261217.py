import json
from pathlib import Path
import unittest
from unicodedata import normalize

DATA = Path(__file__).resolve().parents[1] / "assets/data"


def n(s):
    return normalize("NFC", s)


def cards(file):
    return json.loads((DATA / file).read_text())["entries"]


class Print364RightMiddle(unittest.TestCase):
    def test_existing_textbook_ids_gain_only_cross_reference(self):
        for unit, day, number, lemma in (
            ("v3u08", "10", "055", "نَادِرَةٌ"),
            ("v3u15", "08", "048", "نَادٍ"),
        ):
            card = next(x for x in cards(f"entries_bayna_textbook_{unit}_202612{day}.json")
                        if x["id"] == f"bayna_textbook_{unit}_{number}")
            self.assertTrue(card["book_references"])
            self.assertEqual(card["source_provenance"]["cross_reference"], n(lemma))
            self.assertEqual(card["source_provenance"]["printed_page"], 364)
            self.assertTrue(all(x == "editorial_example_i3rab_reviewed" for x in card["example_evidence"]))

    def test_two_missing_reference_headwords_restored_without_chapter_assignment(self):
        fn = "entries_bayna_print364_right_middle_20261217.json"
        manifest = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertIn(f"assets/data/{fn}", next(v for v in manifest.values() if isinstance(v, list)))
        items = cards(fn)
        self.assertEqual([x["arabic"] for x in items], list(map(n, ["نَوَاعِيرُ", "نَوَافِذُ"])))
        self.assertEqual([x["source_provenance"]["cross_reference"] for x in items],
                         list(map(n, ["نَاعُورَةٌ", "نَافِذَةٌ"])))
        self.assertTrue(all(not x["book_references"] and not x["antonyms"] for x in items))
