import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read


class Print310Left(unittest.TestCase):
    def test_inventory_and_homographs(self):
        fname = 'entries_bayna_print310_left_20261216.json'
        self.assertIn(f'assets/data/{fname}', read('corpus_manifest.json')['files'])
        data = read(fname)
        self.assertEqual((data['printed_page'], data['pdf_page'], data['print_column'], data['original_scan_sha256']),
                         (310, 313, 'left', SCAN))
        self.assertEqual([x['arabic'] for x in data['entries']], list(map(n, 'مَدْخَلٌ مَدَدٌ'.split())))
        self.assertIn(n('مَخْرَجٌ'), data['entries'][0]['antonyms'][0])
        technological = card('entries_nouns_technology_20261025.json','ind_noun_technology_20261026_127')
        self.assertEqual(n(technological['arabic']), n('مُدْخَلٌ'))
        self.assertFalse(technological.get('source_provenance'))
        self.assertEqual(n(card('entries.json','demo4')['arabic']),n('مُدَرِّسَةٌ'))

    def test_examples_and_scope(self):
        praise = card('entries_verbs_social_20261025.json','editorial_verbs_social_20261025_012')
        claimant = card('entries_editorial_law_civics_20261027.json','editorial_law_civics_20261027_046')
        teacher = card('entries.json','demo6')
        school = card('entries.json','l1u4_002')
        smoker = card('entries_bayna_textbook_v4u01_20261210.json','bayna_textbook_v4u01_060')
        for row in (praise, claimant, teacher, school, smoker):
            self.assertEqual(row['source_provenance']['print_column'], 'left')
            self.assertEqual(len(row['examples_ar']),len(row['example_evidence']))
        self.assertIn(n('ذَمَّ'),praise['antonyms'])
        self.assertIn(n('مُدَّعِيًا'), claimant['grammar'][0])
        self.assertIn(n('الْمُدَّعَى عَلَيْهِ'), claimant['antonyms'][0])
        self.assertIn(n('اِبْتِدَائِيَّةٌ'), school['collocations'][0] + ''.join(school['collocations']))
        self.assertEqual(smoker['book_references'][0]['printed_glossary_position'],60)
        self.assertEqual(n(teacher['arabic']),n('مُدَرِّسٌ'))
