import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path("assets/data")
FILE="entries_bayna_print154_left_bottom_20261213.json"
def n(s):
    return normalize("NFC", s)

class BaynaPrint154LeftBottomTest(unittest.TestCase):
    def test_loss_drudgery_and_infinitive_are_distinct(self):
        rows=json.loads((ROOT/FILE).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["رُزْءٌ","رَزَحَ","رَزْقٌ","رَزُنَ"])
        self.assertEqual(rows[0]["source_provenance"]["printed_plural"], "أَرْزَاءٌ")
        self.assertIn("يَرْزَحُ",rows[1]["grammar"][0])
        self.assertEqual(rows[2]["source_provenance"]["cross_reference"], "رَزَقَ")
        self.assertIn(n("الرِّزْقُ"),rows[2]["usage_note_ar"])

    def test_printed_vowel_never_replaces_attested_dignity_vowel(self):
        x=json.loads((ROOT/FILE).read_text())["entries"][-1]
        self.assertEqual(x["source_provenance"]["printed_headword"],"رَزَنَ")
        self.assertEqual(x["source_provenance"]["editorial_headword"],"رَزُنَ")
        self.assertEqual(x["examples_ar"][0],"هَذَا شَيْخٌ رَزِينٌ.")

    def test_provide_keeps_prior_witness_and_preserves_quote_end(self):
        e=next(x for x in json.loads((ROOT/"entries_bayna_textbook_v3u03_20261210.json").read_text())["entries"] if x["id"]=="bayna_textbook_v3u03_023")
        self.assertEqual(e["book_reference"]["printed_glossary_page"],173)
        self.assertIn("لَا تَحْمِلُ رِزْقَهَا",e["examples_ar"][1])
        self.assertTrue(e["examples_ar"][1].endswith(n("وَإِيَّاكُمْ")))
        self.assertNotIn(n("السَّمِيعُ"), e["examples_ar"][1])
