"""Source boundary and attested feminine agreement in a printed example."""
import unittest
from unicodedata import normalize
from tools.test_bayna_print56_open_20261207 import read

class Print58ColumnTransition(unittest.TestCase):
    def test_checked_examples_and_preserved_ids(self):
        rows=read("entries_bayna_print58_20261207.json")["entries"][6:10]
        self.assertEqual([r["arabic"] for r in rows],["اِنْتَعَشَ","اِنْتِفَاضَةٌ","اِنْتَفَخَ","اِنْتَفَعَ"])
        self.assertEqual([r["example_evidence"].count("printed_source_example") for r in rows],[2,1,2,2])
        self.assertTrue(rows[2]["examples_ar"][1].startswith("اِنْتَفَخَتْ بَطْنُهُ"))
        for file,i,w,example in (
            ("entries_level4_draft_03_04.json","l4draft04_035","اِنْتَعَشَ","بَدَأَتِ الْأَسْوَاقُ مَرْحَلَةَ انْتِعَاشٍ."),
            ("entries_rights_procedures_20261025.json","editorial_procedures_20261025_029","اِنْتَفَعَ","حَصَلَ الْمُسْتَأْجِرُ عَلَى حَقِّ الِانْتِفَاعِ بِالْمَكَانِ."),
        ):
            r=next(x for x in read(file)["entries"] if x["id"]==i)
            self.assertEqual(r["source_provenance"]["cross_reference"],w)
            self.assertIn(normalize("NFC",example),r["examples_ar"])
            self.assertNotIn("printed_source_example",r["example_evidence"])
