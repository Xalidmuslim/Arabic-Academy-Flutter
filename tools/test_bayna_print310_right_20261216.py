import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read


class Print310Right(unittest.TestCase):
    def test_inventory_and_distinctions(self):
        for segment, forms in [('right_top','مُدٌّ'),('right_tail','مُدَاعِبٌ مَدَافِنُ مُدَّثِّرٌ')]:
            fname = f'entries_bayna_print310_{segment}_20261216.json'
            self.assertIn(f'assets/data/{fname}', read('corpus_manifest.json')['files'])
            d = read(fname)
            self.assertEqual((d['printed_page'], d['pdf_page'], d['print_column'], d['original_scan_sha256']),
                             (310, 313, 'right', SCAN))
            self.assertEqual([x['arabic'] for x in d['entries']], list(map(n,forms.split())))
        lengthen = card('entries_practical_textiles_20261025.json','editorial_textiles_20261025_067')
        self.assertEqual(n('مَدَّ'),n(lengthen['arabic']))
        self.assertIn(n('إِعَانَةِ'), lengthen['synonyms'][2])
        stay = card('entries_level3_07_08.json','l3u07_018')
        self.assertIn(n('مُدَدٌ'), stay['grammar'][0])
        self.assertEqual(read('entries_bayna_print310_right_tail_20261216.json')['entries'][1]['source_provenance']['cross_reference'],n('مَدْفِنٌ'))

    def test_hadith_variants_and_quran(self):
        mudd = read('entries_bayna_print310_right_top_20261216.json')['entries'][0]
        self.assertEqual(mudd['source_provenance']['hadith_reference'],'سنن أبي داود 92')
        self.assertEqual(mudd['example_evidence'][1], 'printed_hadith_excerpt')
        joking = card('entries_bayna_textbook_v4u02_20261211.json','bayna_textbook_v4u02_056')
        self.assertEqual(joking['example_evidence'][0],'printed_hadith_witness_not_tirmidhi_wording')
        wrapped = read('entries_bayna_print310_right_tail_20261216.json')['entries'][2]
        self.assertEqual(wrapped['source_provenance']['quran_reference'],'74:1-2')
        self.assertEqual(wrapped['examples_ar'][0], n('يَا أَيُّهَا الْمُدَّثِّرُ ۝ قُمْ فَأَنْذِرْ'))
