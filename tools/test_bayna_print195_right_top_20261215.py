import json
import unicodedata
import unittest
from pathlib import Path


class Print195RightTopTest(unittest.TestCase):
    def test_existing_ids_and_distinct_source_contexts(self):
        data = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        f = "entries_bayna_print195_right_top_20261215.json"
        files = json.loads((data / "corpus_manifest.json").read_text())["files"]
        self.assertTrue(f"assets/data/{f}" in files)
        witnesses, = json.loads((data / f).read_text())["entries"]
        self.assertEqual(witnesses["arabic"], n("شُهَدَاءُ"))
        self.assertEqual(witnesses["source_provenance"]["cross_reference"], n("شَهِيدٌ"))

        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())["entries"] if e["id"] == ident)

        testify = row("entries_bayna_textbook_v4u05_20261211.json", "bayna_textbook_v4u05_026")
        fame = row("entries_bayna_textbook_v4u05_20261211.json", "bayna_textbook_v4u05_027")
        month = row("entries.json", "l1u3_026")
        monthly = row("entries_adjectives_context_20261025.json", "ind_adjective_context_20261025_014")
        self.assertEqual(testify["example_evidence"][1], "printed_quran_full_verse_41_20")
        self.assertEqual(testify["examples_ar"][3], n("فَمَنْ شَهِدَ مِنْكُمُ الشَّهْرَ فَلْيَصُمْهُ"))
        self.assertIn(n("خُمُولُ الذِّكْرِ"), fame["antonyms"][0])
        self.assertTrue(month["examples_ar"][0].endswith(n("الْهُدَى وَالْفُرْقَانِ")))
        self.assertIn(n("الشَّهْرُ الْقَمَرِيُّ"), " ".join(month["additional_meanings_ar"]))
        self.assertEqual(monthly["source_provenance"]["printed_headword"], n("شَهْرِيٌّ / شَهْرِيَّةٌ"))
