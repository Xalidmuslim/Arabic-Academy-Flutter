"""Four more printed headings on page 57; preserve old attention examples."""
import unittest
from tools.test_bayna_print56_open_20261207 import read

class Print57RightMidTest(unittest.TestCase):
    def test_printed_articles_and_case_roles(self):
        rows = read("entries_bayna_print57_20261207.json")["entries"][3:5]
        self.assertEqual([r["arabic"] for r in rows], ["اِنْبَلَجَ", "اِنْتَابَ"])
        self.assertIn("اِنْتَابَ الطِّفْلَ الْفَزَعُ",rows[1]["examples_ar"][1])
        self.assertEqual(rows[1]["source_provenance"]["printed_page"], 57)

    def test_old_ids_keep_examples(self):
        for name, id, example, printed in (
            ("entries.json","l2u05_017","يَحْتَاجُ الطَّالِبُ إِلَى الِانْتِبَاهِ.",0),
            ("entries_daily_education_20261025.json","editorial_daily_education_20261025_048","جَذَبَ السُّؤَالُ اِنْتِبَاهَ الطُّلَّابِ.",0),
            ("entries.json","l2u01_041","اِنْتَبَهَ الرَّجُلُ إِلَى أَعْرَاضِ الْمَرَضِ.",3),
        ):
            r=next(e for e in read(name)["entries"] if e["id"]==id)
            self.assertIn(example,r["examples_ar"])
            self.assertEqual(r["example_evidence"].count("printed_source_example"),printed)
            self.assertEqual(r["source_provenance"]["pdf_page"],61)
