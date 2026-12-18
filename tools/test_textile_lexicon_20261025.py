"""Guard independent fully Arabic textile and sewing cards."""
import json
import re
import unittest

from validate_dictionary import ROOT, load_corpus

CHUNK = "assets/data/entries_practical_textiles_20261025.json"


class PracticalTextilesCorpusTests(unittest.TestCase):
    def test_full_original_cards_and_manifest_integration(self):
        manifest = json.loads((ROOT / "assets/data/corpus_manifest.json").read_text(encoding="utf-8"))
        self.assertIn(CHUNK, manifest["files"])
        data = json.loads((ROOT / CHUNK).read_text(encoding="utf-8"))
        self.assertEqual(data["source_status"], "original_textile_lexicon_not_collated_with_textbook")
        entries = data["entries"]
        self.assertGreaterEqual(len(entries), 75)
        self.assertEqual(len({e["id"] for e in entries}), len(entries))
        self.assertEqual(len({e["arabic"] for e in entries}), len(entries))
        polysemy = 0
        for e in entries:
            self.assertTrue(re.search(r"[\u064b-\u0652]", e["arabic"]), e["arabic"])
            self.assertGreaterEqual(len(e["meaning_ar"]), 35, e["arabic"])
            self.assertGreaterEqual(len(e["usage_note_ar"]), 20, e["arabic"])
            for key in ("grammar", "collocations", "examples_ar"):
                self.assertTrue(e[key], e["arabic"])
            for key in ("synonyms", "antonyms", "additional_meanings_ar"):
                self.assertIsInstance(e[key], list, e["arabic"])
            if e["id"] == "editorial_textiles_20261025_021":
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 2, 12))
                self.assertEqual((ref["printed_glossary_position"], ref["printed_lesson_page"]), (14, 324))
                self.assertIn(ref["source_url"], e["sources"])
            elif e["id"] == "editorial_textiles_20261025_058":
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 2, 14))
                self.assertEqual((ref["printed_glossary_position"], ref["printed_lesson_page"]), (47, 376))
                self.assertIn(ref["source_url"], e["sources"])
            elif e["id"] == "editorial_textiles_20261025_059":
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 2, 14))
                self.assertEqual((ref["printed_glossary_position"], ref["printed_lesson_page"]), (17, 376))
                self.assertIn(ref["source_url"], e["sources"])
            elif e["id"] in {"editorial_textiles_20261025_088", "editorial_textiles_20261025_101"}:
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (2, 2, 16, "print_textbook_index_position"))
                self.assertEqual((ref["printed_glossary_position"], ref["printed_lesson_page"], ref["pdf_lesson_page"]), (56 if e["id"].endswith("_088") else 57, 403, 197))
            elif e["id"] in {"editorial_textiles_20261025_067", "editorial_textiles_20261025_078"}:
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (3, 1, 5, "print_textbook_index_position"))
                pos, pdf, head = (27, 115, "مَدَّ / يَمُدُّ") if e["id"].endswith("_067") else (30, 114, "مَزَّقَ / يُمَزِّقُ")
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_lesson_page"], ref["printed_headword"]), (pos, pdf, head))
            elif e["id"] == "editorial_textiles_20261025_039":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (3, 2, 9, "print_textbook_index_position"))
                self.assertEqual((ref["printed_glossary_position"], ref["printed_glossary_page"],
                                  ref["pdf_glossary_page"], ref["printed_headword"]), (27, 384, 200, "زِيٌّ"))
                self.assertNotIn("pdf_lesson_page", ref)
            elif e["id"] == "editorial_textiles_20261025_046":
                ref, = e["book_references"]
                self.assertEqual(
                    tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                          "printed_glossary_position", "pdf_glossary_page",
                                          "pdf_lesson_page", "printed_headword")),
                    (4, 2, 9, "print_textbook_index_position", 60, 218, 21, "نَمَط"),
                )
            elif e["id"] in {"editorial_textiles_20261025_001", "editorial_textiles_20261025_004"}:
                ref, = e["book_references"]
                pos = 27 if e["id"].endswith("_001") else 28
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (4, 2, 13, "print_textbook_index_position"))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (pos, 219, 333, 117))
            elif e["id"] != "editorial_textiles_20261025_057":
                self.assertEqual(e["book_references"], [])
            if e["id"] == "editorial_textiles_20261025_021":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/خيط", e["sources"])
            elif e["id"] == "editorial_textiles_20261025_058":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/لبس", e["sources"])
            elif e["id"] == "editorial_textiles_20261025_059":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/خلع", e["sources"])
            elif e["id"] == "editorial_textiles_20261025_076":
                self.assertEqual(e["source_provenance"]["printed_page"], 61)
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/فكك", e["sources"])
            elif e["id"] == "editorial_textiles_20261025_072":
                self.assertEqual(e["source_provenance"]["printed_page"], 62)
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/كمش", e["sources"])
            elif e["id"] in {"editorial_textiles_20261025_088", "editorial_textiles_20261025_101"}:
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + ("نسج" if e["id"].endswith("_088") else "نظف"), e["sources"])
            elif e["id"] in {"editorial_textiles_20261025_067", "editorial_textiles_20261025_078"}:
                root, pdf = ("مدد", 115) if e["id"].endswith("_067") else ("مزق", 114)
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    f"https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page={pdf}",
                    f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}",
                ] + (["https://quran.ksu.edu.sa/tafseer/tabary/sura34-aya19.html"] if pdf == 114 else []))
                if pdf == 114:
                    self.assertEqual(e["source_provenance"]["printed_page"], 316)
            elif e["id"] == "editorial_textiles_20261025_039":
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=200",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/زيى",
                    "https://ablibrary.net/book_content/b/3502/367?lang=ar",
                ])
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (169, 173))
            elif e["id"] == "editorial_textiles_20261025_046":
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=218",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=21",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نمط",
                ])
            elif e["id"] in {"editorial_textiles_20261025_001", "editorial_textiles_20261025_004"}:
                sources = [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=117",
                ]
                if e["id"].endswith("_001"):
                    sources.append("https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/القطن")
                    sources.append("https://www.arabicacademy.gov.eg/ar/search_engine/roots/قطن")
                else:
                    sources.extend([
                        "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/الكتان",
                        "https://www.islamweb.net/ar/library/content/122/7019/كتن",
                        "https://khzanah.com/books/18108?pageIndex=268",
                    ])
                self.assertEqual(e["sources"], sources)
            elif e["id"] == "editorial_textiles_20261025_090":
                self.assertEqual(e["source_provenance"]["printed_page"], 64)
                self.assertEqual(e["source_provenance"]["pdf_page"], 68)
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/بلو",
                    "https://lisan.digital/ar/kok/بول/sozluk/kitab_ayn",
                ])
            elif e["id"] == "editorial_textiles_20261025_070":
                self.assertEqual(e["source_provenance"]["printed_page"], 72)
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/بَلَّى?exact_search=true",
                    "https://tafsir.app/lisan/بلو",
                ])
            elif e["id"] == "editorial_textiles_20261025_071":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (90, 94))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/مزق"])
            elif e["id"] == "editorial_textiles_20261025_035":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (109, 113))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/جورب",
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/الجورب",
                ])
            elif e["id"] == "editorial_textiles_20261025_019":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (111, 115))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/حشي"])
            elif e["id"] == "editorial_textiles_20261025_036":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (114, 118))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حذو'])
            elif e["id"] == "editorial_textiles_20261025_003":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (116, 120))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حرر', 'https://quran.com/22/23', 'https://quran.com/35/33'])
            elif e["id"] == "editorial_textiles_20261025_080":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (132, 136))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خشن",
                    "https://tafsir.app/lisan/خشن",
                ])
            elif e["id"] == "editorial_textiles_20261025_024":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (159, 163))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/رقع",
                    "https://sunnah.com/tirmidhi:3954",
                ])
            elif e["id"] == "editorial_textiles_20261025_034":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (177, 181))
                self.assertEqual(e["sources"], [
                    "https://www.islamweb.net/ar/library/content/122/3814/?idfrom=&idto=&start=",
                    "https://library.ksaa.gov.sa/links/epubs/muejam_sahih_allahn.pdf#page=163",
                ])
            elif e["id"] == "editorial_textiles_20261025_002":
                pr = e["source_provenance"]
                self.assertEqual((pr["printed_page"], pr["pdf_page"], pr["quran_reference"]), (206, 210, "16:80"))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/صوف",
                    "https://quran.ksu.edu.sa/tafseer/baghawy/sura16-aya80.html",
                ])
            elif e["id"] == "editorial_textiles_20261025_047":
                pr = e["source_provenance"]
                self.assertEqual((pr["printed_page"], pr["pdf_page"], pr["print_column"]), (215, 219, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/طرز"])
            elif e["id"] == "editorial_textiles_20261025_053":
                pr = e["source_provenance"]
                self.assertEqual((pr["printed_page"], pr["pdf_page"], pr["print_column"]), (219, 223, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/طوي"])
            elif e["id"] == "editorial_textiles_20261025_063":
                pr = e["source_provenance"]
                self.assertEqual((pr["printed_page"], pr["pdf_page"], pr["print_column"]), (233, 238, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عصر"])
            elif e["id"] == "editorial_textiles_20261025_050":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (246, 251, "left"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/غزل', 'https://quran.com/16/92'])
            elif e["id"] == "editorial_textiles_20261025_061":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (246, 251, "left"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/غسل', 'https://quran.com/5/6'])
            elif e["id"] == "editorial_textiles_20261025_055":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (253, 258, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/فتق",
                                                "https://quran.com/21/30"])
            elif e["id"] in {"editorial_textiles_20261025_051", "editorial_textiles_20261025_064"}:
                p = e["source_provenance"]
                cut = e["id"].endswith("_051")
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (271, 276, "right" if cut else "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + ("قصص" if cut else "قصر")] + (["https://quran.com/12/3"] if cut else []))
            elif e["id"] == "editorial_textiles_20261025_007":
                source = e["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (275, 280, "right"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قمش'])
            elif e["id"] == "editorial_textiles_20261025_052":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (288, 293, "left"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/كوي'])
            elif e["id"] == "editorial_textiles_20261025_057":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (293, 297, "right"))
                base = "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page="
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/لفف",
                    "https://usul.ai/ar/t/dictionary-of-linguistic-correctness/950",
                    base + "201", base + "214", base + "168",
                ])
                self.assertEqual(e["book_references"], [e["book_reference"]])
                ref = e["book_reference"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (3, 2, 16))
                self.assertEqual((ref["index"], ref["printed_glossary_position"]), (96, 52))
                self.assertEqual((ref["printed_glossary_page"], ref["pdf_glossary_page"]), (385, 201))
                self.assertEqual((ref["printed_lesson_page"], ref["pdf_lesson_page"]), (352, 168))
                self.assertEqual(ref["printed_headword"], "لَفَّ / يَلِفُّ")
                self.assertIn("يَلُفُّ", " ".join(e["grammar"]))
                self.assertIn("يَلِفُّ", " ".join(e["grammar"]))
                self.assertEqual([x["source_url"] for x in e["source_evidence"]], e["sources"])
            elif e["id"] == "editorial_textiles_20261025_082":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (296, 299, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/لين"])
            elif e["id"] == "editorial_textiles_20261025_083":
                provenance = e["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (304, 307, "left"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/متن', 'https://quran.com/51/58'])
            elif e["id"] == "editorial_textiles_20261025_068":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (355, 358, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نسج", "https://www.islamweb.net/ar/library/content/122/8214/نسج", "https://download.almohsinlibrary.com/ARAB/ARAB022.pdf#page=15"])
            elif e["id"] == "editorial_textiles_20261025_032":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (327, 330, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عطف"])
            elif e["id"] == "editorial_textiles_20261025_031":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_segment"]), (378, 381, "left_tail"))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/وشح",
                    "https://www.islamweb.net/ar/library/content/122/9034/وشح",
                    "https://thezay.org/product/40447?lang=ar",
                ])
            else:
                self.assertEqual(e["sources"], [])
            self.assertEqual(e["editorial_level_hint"], 2)
            text_fields = [e["arabic"], e["meaning_ar"], e["usage_note_ar"]]
            for key in ("grammar", "collocations", "examples_ar", "additional_meanings_ar"):
                text_fields.extend(e[key])
            self.assertIsNone(re.search(r"[A-Za-zА-Яа-яЁё]", " ".join(text_fields)), e["arabic"])
            polysemy += bool(e["additional_meanings_ar"])
        self.assertGreaterEqual(polysemy, 8)
        indexed = {e["arabic"] for e in load_corpus()["entries"]}
        self.assertTrue({e["arabic"] for e in entries}.issubset(indexed))

if __name__ == "__main__":
    unittest.main()
