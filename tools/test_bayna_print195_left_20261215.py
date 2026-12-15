import json
import unicodedata
import unittest
from pathlib import Path


class Print195LeftTest(unittest.TestCase):
    def test_completion_and_legacy_senses(self):
        data = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        f = "entries_bayna_print195_left_top_20261215.json"
        files = json.loads((data / "corpus_manifest.json").read_text())["files"]
        self.assertTrue(f"assets/data/{f}" in files)
        self.assertEqual([x["arabic"] for x in json.loads((data / f).read_text())["entries"]],
                         list(map(n, ["شِوَاءٌ", "شَوَاهِدُ", "شَوْقٌ", "شَوْكٌ", "شَوَّهَ"])))

        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())["entries"] if e["id"] == ident)

        thing = row("entries.json", "l1u3_022")
        thorn = row("entries_daily_food_20261025.json", "editorial_daily_food_20261025_033")
        lap = row("entries_nouns_sports_recreation_20261026.json", "editorial_sports_20261026_013")
        self.assertEqual(thing["source_provenance"]["example_continuation_pdf_page"], 200)
        self.assertTrue(thing["examples_ar"][1].endswith(n("لِلْمِسْكِينِ؟")))
        self.assertIn(n("أَدَاةٌ"), thorn["meaning_ar"])
        self.assertTrue(any(n("وَاحِدَةُ الشَّوْكِ") in x for x in thorn["additional_meanings_ar"]))
        self.assertTrue(lap["examples_ar"][2].endswith(n("عِنْدَ الصَّفَا.")))
        self.assertIn(n("شَوْطَانِ، لَا شَوْطٌ وَاحِدٌ"), lap["usage_note_ar"])
        right = "entries_bayna_print195_right_bottom_20261215.json"
        gasp, noble, witnesses, months, tasty, martyr = json.loads((data / right).read_text())["entries"]
        self.assertEqual(gasp["arabic"], n("شَهِقَ"))
        self.assertEqual(gasp["source_provenance"]["quran_reference"], "11:106")
        self.assertIn(n("يُحِبُّكَ"), noble["examples_ar"][0])
        self.assertEqual(witnesses["source_provenance"]["cross_reference"], n("شَاهِدٌ"))
        self.assertEqual(months["source_provenance"]["cross_reference"], n("شَهْرٌ"))
        self.assertEqual(martyr["source_provenance"]["example_continuation_print_column"], "left")
