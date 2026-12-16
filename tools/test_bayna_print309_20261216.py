import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read


class Print309(unittest.TestCase):
    def test_inventory_and_homographs(self):
        for segment, lemma in [('right','مُخْزٍ'),('left','مِخْلَبٌ')]:
            fname = f'entries_bayna_print309_{segment}_20261216.json'
            self.assertIn(f'assets/data/{fname}', read('corpus_manifest.json')['files'])
            d = read(fname)
            self.assertEqual((d['printed_page'], d['pdf_page'], d['print_column'], d['original_scan_sha256']),
                             (309, 312, segment, SCAN))
            self.assertEqual([x['arabic'] for x in d['entries']], [n(lemma)])
        exit_ = card('entries_level2_07_08.json','l2u07_023')
        actor = card('entries_nouns_arts_media_20261026.json','editorial_arts_20261026_085')
        output = card('entries_nouns_technology_20261025.json','ind_noun_technology_20261026_128')
        self.assertEqual(len({x['arabic'] for x in (exit_, actor, output)}),3)
        self.assertEqual(n('مَدْخَلٌ'), exit_['antonyms'][0].split(':')[0])
        self.assertFalse(output.get('source_provenance',{}).get('printed_page')==309)

    def test_exact_quote_boundaries(self):
        opinions = card('entries_adjectives_material_20261025.json', 'ind_adjective_material_20261025_104')
        self.assertEqual(opinions['examples_ar'][2], n('إِنَّكُمْ لَفِي قَوْلٍ مُخْتَلِفٍ'))
        self.assertEqual(opinions['example_evidence'][2], 'printed_quran_full_verse')
        loyalty = card('entries_adjectives_character_20261025.json', 'ind_adjective_character_20261025_013')
        self.assertEqual(loyalty['examples_ar'][1], n('مُخْلِصِينَ لَهُ الدِّينَ'))
        self.assertEqual(loyalty['example_evidence'][1], 'printed_quran_shared_excerpt')
        self.assertNotIn('quran_reference', loyalty['source_provenance'])
        self.assertEqual(len(loyalty['source_provenance']['quran_references']), 7)

    def test_camp_keeps_continuation_on_next_page(self):
        c = card('entries_daily_travel_20261025.json', 'editorial_daily_travel_20261025_055')
        self.assertEqual(c['source_provenance']['print_continues_on'], {'printed_page':310,'pdf_page':313})
        self.assertEqual(c['examples_ar'][2], n('إِلَى مَتَى يُقِيمُ اللَّاجِئُونَ فِي هَذِهِ الْمُخَيَّمَاتِ؟'))
        self.assertEqual(c['example_evidence'][2], 'printed_source_example')
