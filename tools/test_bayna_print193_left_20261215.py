import json
import unicodedata
import unittest
from pathlib import Path


class Print193LeftTest(unittest.TestCase):
    def test_homonyms_printed_extracts_and_distinct_examples(self):
        data = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        f = "entries_bayna_print193_left_top_20261215.json"
        files = json.loads((data / "corpus_manifest.json").read_text())["files"]
        self.assertTrue(f"assets/data/{f}" in files)
        complaints, thanks, shape, weaken = json.loads((data / f).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in (complaints, thanks, shape, weaken)],
                         list(map(n, ["شَكَاوَى", "شُكْرٌ", "شَكَّلَ", "شَلَّ"])))
        self.assertEqual(complaints["source_provenance"]["cross_reference"], n("شَكْوَى"))
        self.assertEqual(thanks["source_provenance"]["cross_reference"], n("شَكَرَ"))
        self.assertEqual(shape["example_evidence"][2], "editorial_example_i3rab_reviewed")
        self.assertEqual(weaken["example_evidence"][0], "printed_sira_report_not_authenticated_hadith")

        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())["entries"] if e["id"] == ident)

        doubt = row("entries_verbs_social_20261025.json", "editorial_verbs_social_20261025_037")
        the_doubt = row("entries_bayna_textbook_v3u04_20261210.json", "bayna_textbook_v3u04_029")
        thank = row("entries.json", "l1u5_032")
        self.assertNotEqual(doubt["arabic"], the_doubt["arabic"])
        self.assertEqual(doubt["examples_ar"][1:3], list(map(n, [
            "وَإِنَّنَا لَفِي شَكٍّ مِمَّا تَدْعُونَا إِلَيْهِ مُرِيبٍ",
            "فَمَا زِلْتُمْ فِي شَكٍّ مِمَّا جَاءَكُمْ بِهِ",
        ])))
        self.assertEqual(thank["source_provenance"]["quran_reference"], "27:40")
        self.assertEqual(thank["examples_ar"][1], n("وَمَنْ شَكَرَ فَإِنَّمَا يَشْكُرُ لِنَفْسِهِ"))
