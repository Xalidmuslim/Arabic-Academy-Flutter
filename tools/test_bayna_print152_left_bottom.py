import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path("assets/data")

def rows():
    return json.loads((ROOT / "entries_bayna_print152_left_bottom_20261213.json").read_text())["entries"]

class BaynaPrint152LeftBottomTest(unittest.TestCase):
    def test_scale_and_choice_keep_distinct_forms_and_examples(self):
        scale, choice, _, _ = rows()
        self.assertEqual(scale["arabic"], "رَجَحَ")
        self.assertEqual(scale["source_provenance"]["printed_present"], "يَرْجُحُ")
        self.assertEqual(scale["source_provenance"]["printed_verbal_nouns"], ["رُجْحَانٌ", "رُجُوحٌ"])
        self.assertEqual(choice["arabic"], normalize("NFC", "رَجَّحَ"))
        self.assertEqual(choice["examples_ar"], [normalize("NFC", "أَيَّ الْحَلَّيْنِ تُرَجِّحُ؟")])

    def test_damma_and_kasra_link_to_their_own_quran_refs(self):
        _, _, idols, affliction = rows()
        self.assertEqual(idols["arabic"], "رُجْزٌ")
        self.assertEqual(affliction["arabic"], "رِجْزٌ")
        self.assertEqual(idols["source_provenance"]["quran_reference"], "74:5")
        self.assertEqual(affliction["source_provenance"]["quran_reference"], "7:134")
        self.assertEqual(idols["examples_ar"][0], normalize("NFC", "وَالرُّجْزَ فَاهْجُرْ."))
        self.assertEqual(affliction["examples_ar"][1], normalize("NFC", "لَئِنْ كَشَفْتَ عَنَّا الرِّجْزَ لَنُؤْمِنَنَّ لَكَ وَلَنُرْسِلَنَّ مَعَكَ بَنِي إِسْرَائِيلَ."))
