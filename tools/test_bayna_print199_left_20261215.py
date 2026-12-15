import json
import unicodedata
import unittest
from pathlib import Path


class Print199LeftTest(unittest.TestCase):
    def test_examples_boundaries_and_retained_senses(self):
        data = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        f = "entries_bayna_print199_left_top_20261215.json"
        files = json.loads((data / "corpus_manifest.json").read_text())["files"]
        self.assertTrue(f"assets/data/{f}" in files)
        plates, noise, rocks, repel = json.loads((data / f).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in (plates, noise, rocks, repel)],
                         list(map(n, ["صُحُونٌ", "صَخَبٌ", "صُخُورٌ", "صَدَّ"])))
        self.assertEqual(repel["source_provenance"]["example_continuation_pdf_page"], 204)
        self.assertEqual(repel["examples_ar"][2], n("فَمِنْهُمْ مَنْ آمَنَ بِهِ وَمِنْهُمْ مَنْ صَدَّ عَنْهُ"))
        self.assertTrue(repel["examples_ar"][3].endswith(n("عَنْكَ صُدُودًا")))

        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())["entries"] if e["id"] == ident)

        correct = row("entries.json", "l1u6_008")
        paper = row("entries.json", "l1u4_009")
        stone = row("entries_nouns_environment_20261025.json", "ind_noun_environment_20261026_070")
        self.assertEqual(correct["source_provenance"]["print_illustration_note"],
                         "arithmetic_examples_labelled_correct_and_deliberately_wrong")
        self.assertIn("٦", correct["usage_note_ar"])
        self.assertEqual(paper["examples_ar"][1], n("إِنَّ هَذَا لَفِي الصُّحُفِ الْأُولَى"))
        self.assertTrue(stone["examples_ar"][0].endswith(n("إِلَى الصَّخْرَةِ")))
