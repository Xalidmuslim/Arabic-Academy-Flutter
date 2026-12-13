import unittest

from test_bayna_print125_20261213 import all_rows, n


def pages():
    found = {126: {}, 127: {}}
    for entry in all_rows():
        proof = entry.get("source_provenance", {})
        page = proof.get("printed_page")
        if page in found:
            found[page][proof["printed_headword"]] = entry
    return found


class Print126127AuditTest(unittest.TestCase):
    def test_exact_standalone_headwords_and_pages(self):
        for page, heads in [
            (126, "حِينٌ حِينَذَاكَ حِينَمَا حَيَوَانٌ"),
            (127, "حَيَوَانِيَّةٌ حَيَوِيٌّ حَيَوِيَّةٌ حَيِيَ"),
        ]:
            entries = pages()[page]
            self.assertEqual(set(entries), set(map(n, heads.split())))
            for entry in entries.values():
                self.assertEqual(entry["source_provenance"]["pdf_page"], page + 4)
                self.assertEqual(len(entry["examples_ar"]), len(entry["example_evidence"]))

    def test_keeps_textbook_senses_distinct_from_printed_ones(self):
        a = pages()
        animal = a[126][n("حَيَوَانٌ")]
        nature = a[127][n("حَيَوَانِيَّةٌ")]
        vital = a[127][n("حَيَوِيَّةٌ")]
        self.assertEqual(animal["id"], "l3u10_002")
        self.assertEqual(nature["id"], "bayna_textbook_v2u13_016")
        self.assertIn(n("مُنْتَسِبَةٌ"), nature["meaning_ar"])
        self.assertIn(n("الطَّبِيعَةِ الْبَشَرِيَّةِ"), " ".join(nature["additional_meanings_ar"]))
        self.assertEqual(vital["id"], "bayna_textbook_v3u14_035")
        self.assertIn(n("النَّشَاطِ"), " ".join(vital["additional_meanings_ar"]))
        self.assertEqual(vital["source_provenance"]["evidence_scope"], "printed_feminine_adjective_only")
        self.assertEqual(len(vital["examples_ar"]), 2)

    def test_distinguishes_attributed_example_from_the_verb(self):
        a = pages()[127][n("حَيِيَ")]
        self.assertEqual(a["source_provenance"]["related_quran_form"], n("أَحْيَا"))
        self.assertNotIn(n("يُحْيِينِ"), " ".join(a["examples_ar"]))
        self.assertIn(n("مَاتَ"), " ".join(a["antonyms"]))
        self.assertIn(n("حَيَاءٌ"), " ".join(a["grammar"]))
        self.assertIn(n("حَيَاةٌ"), " ".join(a["grammar"]))
