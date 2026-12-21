import json
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1] / "assets/data"
FILES=("entries","entries_level3_01_02","entries_bayna_print105_20261213",
       "entries_bayna_textbook_v1u6_20261209","entries_bayna_textbook_v1u14_20261209")
WORDS=(
    ("bayna_textbook_v1u14_042","عِنْدَ",120,239,244),
    ("level1_topic1_052","أَنْتَ",121,32,36),
    ("bayna_textbook_v1u6_010","الثَّامِنَةَ",123,96,100),
    ("l3u02_019","النَّوْمِ",123,364,367),
    ("demo12","أُسْرَةُ",124,12,16),
    ("bayna_print105_20261213_016","الْجُلُوسِ",124,105,109),
    ("l1u2_009","الْجَدَّةُ",124,102,106),
    ("l1u2_008","الْجَدُّ",124,102,106),
)

class Topic4ReadingWords(unittest.TestCase):
    def test_exact_source_form_and_lesson_page_separate_from_dictionary(self):
        cards={e["id"]:e for f in FILES
               for e in json.loads((ROOT / (f+".json")).read_text())["entries"]}
        for number,(wid,label,pdf,dp,df) in enumerate(WORDS,80):
            with self.subTest(id=wid):
                e=cards[wid]
                r,=(r for r in e["book_references"] if (r["book"],r["chapter"])==(1,4))
                self.assertEqual((r["source_type"],r["part"],r["index"]),
                                 ("print_textbook_lesson_word",1,number))
                self.assertEqual((r["printed_lesson_page"],r["pdf_lesson_page"]),(pdf-22,pdf))
                self.assertEqual(r["printed_headword"],normalize("NFC",label))
                self.assertNotIn("printed_glossary_position",r)
                self.assertEqual((e["source_provenance"]["printed_page"],
                                  e["source_provenance"]["pdf_page"]),(dp,df))
                self.assertEqual(len(e["examples_ar"]),len(e["example_evidence"]))
                self.assertIn("printed_textbook_example",e["example_evidence"])
                for s in (e["meaning_ar"],e["usage_note_ar"],*e["grammar"],
                          *e["examples_ar"],*e["synonyms"],*e["antonyms"]):
                    self.assertNotRegex(s,r"[А-Яа-яЁё]")
                    self.assertEqual(s,normalize("NFC",s))
        self.assertEqual(cards["l1u2_009"]["source_provenance"]["evidence_scope"],
                         "feminine_form_and_gloss_within_masculine_entry")
        self.assertNotIn(" ",cards["l3u02_019"]["arabic"])
        self.assertNotIn(" ",cards["bayna_print105_20261213_016"]["arabic"])
