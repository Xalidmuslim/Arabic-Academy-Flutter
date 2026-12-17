import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / "assets/data"


class Print374RightTailTest(unittest.TestCase):
    def test_distinct_lexemes_and_two_verified_quran_citations(self):
        tail_file = "entries_bayna_print374_right_tail_20261217.json"
        m = json.loads((D / "corpus_manifest.json").read_bytes())
        self.assertEqual(m["files"].count("assets/data/" + tail_file), 1)
        a, b = json.loads((D / tail_file).read_bytes())["entries"]
        self.assertEqual((a["arabic"], b["arabic"]), ("وَافَى", "وَاقِعَةٌ"))
        self.assertEqual(b["source_provenance"]["continues_on_column"], "left")
        rows = json.loads((D / "entries_bayna_textbook_v3u03_20261210.json").read_bytes())["entries"]
        c = next(row for row in rows if row["id"] == "bayna_textbook_v3u03_047")
        self.assertEqual(c["book_reference"]["printed_lesson_page"], 43)
        for row, ref, excerpt in ((b, "69:15", "فَيَوْمَئِذٍ وَقَعَتِ الْوَاقِعَةُ"), (c, "70:1", "سَأَلَ سَائِلٌ بِعَذَابٍ وَاقِعٍ")):
            p = row["source_provenance"]
            self.assertEqual((p["quran_reference"], p["printed_page"], p["pdf_page"]), (ref, 374, 377))
            i = row["examples_ar"].index(normalize("NFC", excerpt))
            self.assertEqual(row["example_evidence"][i], "printed_quran_excerpt")
