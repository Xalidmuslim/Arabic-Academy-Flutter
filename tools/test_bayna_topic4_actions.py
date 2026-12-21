import json
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1] / "assets/data"
FILES = (
    "entries", "entries_level2_11_12", "entries_level2_09_10",
    "entries_bayna_textbook_v1u1_20261208", "entries_bayna_textbook_v1u4_20261209",
)
ADDED = (
    ("demo31", "يَقْرَأُ", 268, 273),
    ("l2u11_007", "الْقُرْآنَ", 268, 273),
    ("l1u2_034", "يَتَوَضَّأُ", 94, 98),
    ("l1u2_036", "يُصَلِّي", 204, 208),
    ("bayna_textbook_v1u1_044", "الْوَاحِدَة", 373, 376),
)
OLDER = (
    ("l1u3_033", 50, "يُشَاهِدُ"),
    ("l2u09_016", 43, "التِّلْفَازَ"),
    ("l1u3_040", 53, "يَنَامُ"),
    ("bayna_textbook_v1u4_033", 52, "الْمَلَابِسَ"),
)


class Topic4ActionsTests(unittest.TestCase):
    def test_scoped_forms_share_older_cards_and_do_not_create_phrases(self):
        cards = {e["id"]: e for f in FILES
                 for e in json.loads((ROOT / (f+".json")).read_text())["entries"]}
        def topic_ref(e):
            r, = (r for r in e["book_references"] if (r["book"], r["chapter"]) == (1, 4))
            return r
        for i, (wid, label, print_page, pdf_page) in enumerate(ADDED, 75):
            with self.subTest(id=wid):
                e = cards[wid]
                r = topic_ref(e)
                self.assertEqual((r["source_type"],r["part"],r["index"]),
                                 ("print_textbook_lesson_word",1,i))
                self.assertEqual((r["printed_lesson_page"],r["pdf_lesson_page"]),(90,112))
                self.assertEqual(r["printed_headword"],normalize("NFC",label))
                self.assertNotIn("printed_glossary_position",r)
                self.assertEqual((e["source_provenance"]["printed_page"],
                                  e["source_provenance"]["pdf_page"]),(print_page,pdf_page))
                self.assertEqual(len(e["examples_ar"]),len(e["example_evidence"]))
                for t in (e["meaning_ar"],e["usage_note_ar"],*e["grammar"],*e["synonyms"],*e["antonyms"]):
                    self.assertEqual(t, normalize("NFC",t))
                    self.assertNotRegex(t,r"[А-Яа-яЁё]")
        for wid,i,label in OLDER:
            with self.subTest(id=wid):
                r=topic_ref(cards[wid])
                self.assertEqual((r["index"],r["source_type"]),(i,"print_textbook_index_position"))
                w,=(w for w in r.get("additional_lesson_witnesses",[]) if w["pdf_page"]==112)
                self.assertEqual((w["printed_page"],w["form"]),(90,normalize("NFC",label)))
