import json
import unicodedata
import unittest
from pathlib import Path


class Print193RightTopTest(unittest.TestCase):
    def test_quote_boundaries_and_existing_ids(self):
        data = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print193_right_top_20261215.json'
        files = json.loads((data / 'corpus_manifest.json').read_text())['files']
        self.assertTrue(f'assets/data/{f}' in files)
        misery, = json.loads((data / f).read_text())['entries']
        self.assertEqual(misery['arabic'], n('شَقَاءٌ'))
        self.assertTrue(misery['antonyms'][0].startswith(n('سَعَادَةٌ')))

        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())['entries'] if e['id'] == ident)

        intercession = row('entries_bayna_textbook_v3u09_20261210.json', 'bayna_textbook_v3u09_032')
        mercy = row('entries_level3_09_10.json', 'l3u10_005')
        heal = row('entries.json', 'l1u15_038')
        split = row('entries_verbs_nature_20261025.json', 'editorial_verbs_nature_20261025_085')
        crack = row('entries_practical_crafts_20261025.json', 'editorial_crafts_20261025_071')
        self.assertEqual(intercession['source_provenance']['quran_reference'], '4:85')
        self.assertTrue(intercession['examples_ar'][0].endswith(n('كِفْلٌ مِنْهَا')))
        self.assertIn(n('رَحْمَةٌ'), mercy['synonyms'][0])
        self.assertEqual(heal['examples_ar'][1], n('وَإِذَا مَرِضْتُ فَهُوَ يَشْفِينِ'))
        self.assertEqual(split['examples_ar'][1:3], list(map(n, ['وَمَا أُرِيدُ أَنْ أَشُقَّ عَلَيْكَ', 'ثُمَّ شَقَقْنَا الْأَرْضَ شَقًّا'])))
        self.assertNotEqual(split['arabic'], crack['arabic'])
