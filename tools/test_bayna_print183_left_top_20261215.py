import json
import unittest
import unicodedata
from pathlib import Path


class Print183LeftTopTest(unittest.TestCase):
    def test_calendar_plural_and_sleep_registers_are_separate(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print183_left_top_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        year, distract, insomnia = json.loads((d/f).read_text())['entries']
        self.assertEqual(year['arabic'], n('سِنِينَ'))
        self.assertEqual(year['source_provenance']['cross_reference'], n('سَنَةٌ'))
        self.assertEqual(distract['examples_ar'][1], n('الَّذِينَ هُمْ عَنْ صَلَاتِهِمْ سَاهُونَ'))
        self.assertEqual(distract['source_provenance']['quran_reference'], '107:5')
        self.assertEqual(insomnia['arabic'], n('سُهَادٌ'))
        stay = next(row for row in json.loads((d/'entries_bayna_textbook_v2u03_20261210.json').read_text())['entries']
                    if row['id'] == 'bayna_textbook_v2u03_029')
        self.assertEqual(stay['source_provenance']['printed_page'], 183)
        self.assertEqual(stay['book_references'][0]['printed_glossary_page'], 200)
        self.assertEqual(stay['examples_ar'][0], n('كَانَ الطِّفْلُ مَرِيضًا، فَسَهِرَتْ أُمُّهُ بِجَانِبِهِ.'))
