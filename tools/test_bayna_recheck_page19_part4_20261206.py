import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "assets/data"


def index(name, key="id"):
    return {r[key]: r for r in json.loads((DATA / (name + ".json")).read_text())["entries"]}


class RecheckPageNineteenPartFour(unittest.TestCase):
    def test_scoped_revisions_preserve_sources_and_overlay(self):
        raw = index("entries_bayna_scan_verified_20261112")
        restored = index("entries_bayna_print15_19_restored_20261121")
        overlay = index("reviewed_articles_v1", "arabic")
        ledger = (ROOT / "docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv").read_text()
        for row, word, field, marker in (
            (raw["bayna_scan_v1_432"], "إِعْدَادٌ", "synonyms", "تَحْضِيرٌ"),
            (raw["bayna_scan_v1_433"], "أَعْدَى", "grammar", "أَعْدِ"),
            (raw["bayna_scan_v1_434"], "أَعْذَارٌ", "grammar", "عُذْرَانِ"),
            (restored["bayna_print15_19_restored_20261121_003"], "أَعْذَاقٌ", "synonyms", "قِنْوَانٌ"),
        ):
            with self.subTest(word=word):
                self.assertEqual(row["arabic"], word)
                self.assertIn(normalize("NFC", marker), " ".join(row[field]))
                self.assertEqual(row["examples_ar"], [r["ar"] for r in overlay[word]["examples"]])
                self.assertRegex(ledger, rf"{word}\t[^\n]*\t19/23\tyes\tchecked_2026-12-06\n")
        self.assertEqual(raw["bayna_scan_v1_435"]["source_provenance"]["printed_page"], 22)
        self.assertEqual([x.get("provenance") for x in overlay["أَعْدَى"]["examples"]][-2:],
                         ["printed_source_example"] * 2)
        tech = index("entries_nouns_technology_20261025")["ind_noun_technology_20261026_063"]
        self.assertNotIn("source_provenance", tech)
        self.assertIn(normalize("NFC", "إِعْدَادَاتٍ"), " ".join(tech["grammar"]))
