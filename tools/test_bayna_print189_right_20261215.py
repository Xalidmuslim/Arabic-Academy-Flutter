import json
import unicodedata
import unittest
from pathlib import Path


class Print189RightTest(unittest.TestCase):
    def test_existing_lemmas_and_exact_citations(self):
        data = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print189_right_top_20261215.json'
        self.assertIn(f'assets/data/{f}', json.loads((data / 'corpus_manifest.json').read_text())['files'])
        griefs, sad, scarce, stinginess = json.loads((data / f).read_text())['entries']
        self.assertEqual(griefs['source_provenance']['cross_reference'], n('شَجَنٌ'))
        self.assertEqual(sad['examples_ar'][0], n('وَيْلٌ لِلشَّجِيِّ مِنَ الْخَلِيِّ.'))
        self.assertEqual(scarce['arabic'], n('شَحَّ'))
        self.assertEqual(stinginess['arabic'], n('شُحٌّ'))
        self.assertEqual(stinginess['source_provenance']['quran_references'], ['59:9', '64:16'])
        self.assertEqual(stinginess['examples_ar'][2], n('وَمَنْ يُوقَ شُحَّ نَفْسِهِ فَأُولَئِكَ هُمُ الْمُفْلِحُونَ'))
        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())['entries'] if e['id'] == ident)
        fat = row('entries_bayna_textbook_v2u01_20261209.json', 'bayna_textbook_v2u01_036')
        self.assertEqual(fat['examples_ar'][1], n('وَمِنَ الْبَقَرِ وَالْغَنَمِ حَرَّمْنَا عَلَيْهِمْ شُحُومَهُمَا'))
        self.assertEqual(fat['source_provenance']['quran_reference'], '6:146')
        load = row('entries_level2_15_16.json', 'l2u16_033')
        self.assertEqual(load['examples_ar'][0], n('اِشْحَنْ بَطَّارِيَّةَ جِهَازِكَ.'))
        self.assertEqual(row('entries_level2_15_16.json', 'l2u16_012')['arabic'], n('شَحْنٌ'))
        miserly = row('entries_bayna_textbook_v3u11_20261210.json', 'bayna_textbook_v3u11_032')
        self.assertEqual(miserly['examples_ar'][1], n('أَشِحَّةً عَلَيْكُمْ فَإِذَا جَاءَ الْخَوْفُ رَأَيْتَهُمْ يَنْظُرُونَ إِلَيْكَ'))
        self.assertEqual(miserly['source_provenance']['quran_reference'], '33:19')
        self.assertEqual(row('entries.json', 'l1u16_004')['source_provenance']['printed_page'], 189)
