import json
from pathlib import Path
import unittest

class Print45(unittest.TestCase):
    p=Path('assets/data')
    def rows(self,fn):
        return json.loads((self.p/fn).read_text())['entries']
    def row(self,fn,key):
        return next(e for e in self.rows(fn) if e['id']==key)

    def test_right_opening_and_existing_ids(self):
        f='entries_bayna_print45_20261207.json'
        self.assertIn(str(self.p/f),json.loads((self.p/'corpus_manifest.json').read_text())['files'])
        rows=self.rows(f)[:3]
        self.assertEqual([e['arabic'] for e in rows],['اِسْتِخْرَاجٌ','اِسْتَخْلَفَ','اِسْتَدَانَ'])
        self.assertEqual(rows[1]['example_evidence'][0],'printed_example_with_editorial_vocalization')
        self.assertEqual(rows[1]['examples_ar'][1],'﴿لَيَسْتَخْلِفَنَّهُمْ فِي الْأَرْضِ كَمَا اسْتَخْلَفَ الَّذِينَ مِنْ قَبْلِهِمْ﴾')
        for fn,key,n in [('entries_verbs_nature_20261025.json','editorial_verbs_nature_20261025_088',2),('entries_level2_13_14.json','l2u13_028',2),('entries_verbs_nature_20261025.json','editorial_verbs_nature_20261025_017',2)]:
            e=self.row(fn,key)
            self.assertEqual((e['source_provenance']['printed_page'],e['source_provenance']['pdf_page']),(45,49))
            self.assertEqual(e['example_evidence'].count('printed_source_example'),n)
            self.assertEqual(e['example_evidence'][-1],'editorial_example_i3rab_reviewed')

    def test_right_tail_and_textbook_ids(self):
        rows=self.rows('entries_bayna_print45_20261207.json')[3:5]
        self.assertEqual([e['arabic'] for e in rows],['اِسْتَدْبَرَ','اِسْتَدْعَى'])
        self.assertEqual(rows[0]['example_evidence'][0],'printed_excerpt_visually_checked')
        self.assertEqual(rows[0]['examples_ar'][0],'لَا تَسْتَقْبِلُوا الْقِبْلَةَ وَلَا تَسْتَدْبِرُوهَا.')
        for filename,k,is_verb in [
            ('entries.json','l1u7_021',False),('entries.json','l1u7_027',True),
            ('entries_level3_01_02.json','l3u02_018',False),
            ('entries_verbs_home_20261025.json','editorial_verbs_home_20261025_013',True),
            ('entries_nouns_time_planning_20261026.json','editorial_time_20261026_065',False),
        ]:
            e=self.row(filename,k)
            self.assertEqual(e['source_provenance']['printed_page'],45)
            self.assertEqual(e['example_evidence'].count('printed_source_example'),int(is_verb))
            if k == 'l1u7_021':
                self.assertEqual(e['example_evidence'][-2:], [
                    'editorial_example_i3rab_reviewed', 'printed_textbook_example',
                ])
                lesson, = (r for r in e['book_references']
                           if r['source_type'] == 'print_textbook_index_position')
                self.assertEqual(lesson['pdf_lesson_page'], 190)
                self.assertEqual(e['examples_ar'][-1], lesson['verified_lesson_phrase'])
            else:
                self.assertEqual(e['example_evidence'][-1],'editorial_example_i3rab_reviewed')
            if not is_verb:
                self.assertEqual(e['source_provenance']['cross_reference'],'اسْتَرَاحَ')

    def test_left_opening_retains_printed_uses_and_old_ids(self):
        rows=self.rows('entries_bayna_print45_20261207.json')[5:8]
        self.assertEqual([e['arabic'] for e in rows],['اِسْتَرْخَى','اِسْتَرْشَدَ','اِسْتَرْضَى'])
        self.assertEqual([e['example_evidence'].count('printed_source_example') for e in rows],[1,2,1])
        x=self.row('entries_emotional_literacy_20261025.json','editorial_emotional_20261025_039')
        self.assertEqual(x['source_provenance']['cross_reference'],'اسْتَرْخَى')
        x=self.row('entries_advanced_verbs_20261025.json','l4independent_20261025_b_052')
        self.assertIn('مَا خَابَ مَنِ اسْتَشَارَ.',x['examples_ar'])
        self.assertTrue(x['examples_ar'][0].startswith('اسْتَشَرْتُ وَالِدِي '))
        self.assertEqual(x['example_evidence'][-1],'editorial_example_i3rab_reviewed')

    def test_left_tail_distinguishes_verse_quotes_and_editorial_examples(self):
        old=self.row('entries.json','l1u6_012')
        self.assertEqual(old['source_provenance']['printed_page'],45)
        self.assertEqual(old['examples_ar'][0],'﴿هَلْ يَسْتَطِيعُ رَبُّكَ أَنْ يُنَزِّلَ عَلَيْنَا مَائِدَةً مِنَ السَّمَاءِ﴾')
        self.assertIn('لَا أَسْتَطِيعُ الِاسْتِيقَاظَ مُبَكِّرًا.',old['examples_ar'])
        e=self.row('entries_advanced_verbs_20261025.json','l4independent_20261025_b_053')
        self.assertEqual(e['examples_ar'][1],'﴿وَاسْتَعِينُوا بِالصَّبْرِ وَالصَّلَاةِ﴾')
        self.assertEqual(e['example_evidence'].count('printed_source_example'),3)
        rows=self.rows('entries_bayna_print45_20261207.json')
        self.assertEqual(len(rows),9)
        self.assertEqual(rows[-1]['arabic'],'اِسْتَعْبَدَ')
        self.assertTrue(all(e=='editorial_example_i3rab_reviewed' for e in rows[-1]['example_evidence']))
