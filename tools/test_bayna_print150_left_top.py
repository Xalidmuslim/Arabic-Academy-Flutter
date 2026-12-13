import json
from pathlib import Path
import unittest
from unicodedata import normalize


def get(file, wanted):
    p = Path("assets/data") / file
    return next(row for row in json.loads(p.read_text())["entries"] if row["id"] == wanted)


class BaynaPrint150LeftTopTest(unittest.TestCase):
    def test_existing_verb_and_participle_keep_distinct_sources(self):
        verb = get("entries.json", "l2u05_038")
        part = get("entries_bayna_textbook_v3u11_20261210.json", "bayna_textbook_v3u11_021")
        self.assertEqual(verb["arabic"], "رَاجَعَ")
        self.assertEqual(part["arabic"], "رَاجِعٌ")
        self.assertEqual(verb["source_provenance"]["print_column"], "left")
        self.assertEqual(part["source_provenance"]["quran_reference"], "2:156")
        self.assertEqual(part["book_reference"]["printed_glossary_position"], 21)
        self.assertEqual(len(verb["additional_meanings_ar"]), 2)

    def test_pedestrian_keeps_both_printed_plurals_and_excerpt_endpoint(self):
        row = get("entries_nouns_transport_20261025.json", "ind_noun_transport_20261026_031")
        self.assertEqual(row["source_provenance"]["quran_reference"], "22:27")
        self.assertIn("رِجَالٌ", row["grammar"][0])
        self.assertIn(normalize("NFC", "رَجَّالَةٌ"), row["grammar"][0])
        self.assertEqual(row["examples_ar"][1], normalize("NFC", "وَأَذِّنْ فِي النَّاسِ بِالْحَجِّ يَأْتُوكَ رِجَالًا."))
