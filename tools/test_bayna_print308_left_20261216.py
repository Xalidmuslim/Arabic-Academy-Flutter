import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read


class Print308Left(unittest.TestCase):
    def test_left_inventory_quotes_and_cross_page_continuation(self):
        fname = 'entries_bayna_print308_left_20261216.json'
        self.assertIn(f'assets/data/{fname}', read('corpus_manifest.json')['files'])
        d = read(fname)
        self.assertEqual((d['printed_page'], d['pdf_page'], d['original_scan_sha256']),
                         (308, 311, SCAN))
        self.assertEqual([x['arabic'] for x in d['entries']],
                         list(map(n, 'مَخَارِجُ مَخَاضٌ مُخَاطَبٌ مَخَافَةٌ'.split())))
        self.assertEqual(d['entries'][0]['source_provenance']['cross_reference'], n('مَخْرَجٌ'))
        self.assertEqual(d['entries'][1]['example_evidence'][1], 'printed_quran_excerpt')
        self.assertEqual(d['entries'][1]['examples_ar'][1], n('فَأَجَاءَهَا الْمَخَاضُ إِلَى جِذْعِ النَّخْلَةِ'))
        c = card('entries_bayna_textbook_v3u13_20261210.json', 'bayna_textbook_v3u13_060')
        self.assertEqual(c['examples_ar'][1], n('إِنَّ اللَّهَ لَا يُحِبُّ مَنْ كَانَ مُخْتَالًا فَخُورًا'))
        self.assertEqual(c['example_evidence'][1], 'printed_quran_excerpt')
        lab = card('entries.json', 'l1u7_016')
        self.assertEqual(lab['source_provenance']['print_continues_on'], {'printed_page':309,'pdf_page':312})
        self.assertTrue(any(n('لِلتَّدْرِيبِ عَلَى اللُّغَةِ') in x for x in lab['additional_meanings_ar']))
        brain = card('entries_nouns_health_20261025.json', 'ind_noun_health_20261025_068')
        for v in ['أَمْخَاخٌ','مِخَاخٌ','مِخَخَةٌ']:
            self.assertIn(n(v), brain['grammar'][0])
