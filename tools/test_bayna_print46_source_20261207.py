import json
from pathlib import Path
import unittest
import unicodedata as ud

class Print46(unittest.TestCase):
    p=Path('assets/data')
    def row(self,fn,key):
        return next(e for e in json.loads((self.p/fn).read_text())['entries'] if e['id']==key)

    def test_right_opening_and_stable_existing_ids(self):
        f=self.p/'entries_bayna_print46_20261207.json'
        self.assertIn(str(f),json.loads((self.p/'corpus_manifest.json').read_text())['files'])
        rows=json.loads(f.read_text())['entries'][:4]
        self.assertEqual([e['arabic'] for e in rows],[ud.normalize('NFC',x) for x in ['اِسْتَعْذَبَ','اِسْتِعْمَارٌ','اِسْتَعْمَرَ','اِسْتَعْمَلَ']])
        self.assertEqual(rows[0]['example_evidence'],['printed_source_example','external_primary_source_excerpt_i3rab_reviewed','editorial_example_i3rab_reviewed'])
        self.assertIn('يُسْتَعْذَبُ لَهُ الْمَاءُ',rows[0]['examples_ar'][1])
        self.assertEqual(rows[1]['source_provenance']['cross_reference'],'اسْتَعْمَرَ')
        for fn,key in [('entries_level3_01_02.json','l3u02_029'),('entries_daily_education_20261025.json','editorial_daily_education_20261025_065'),('entries_level4_draft_07_08.json','l4draft07_032')]:
            e=self.row(fn,key)
            self.assertEqual((e['source_provenance']['printed_page'],e['source_provenance']['pdf_page']),(46,50))
            self.assertEqual(e['example_evidence'][-1],'editorial_example_i3rab_reviewed')

    def test_right_tail_retains_sources_and_existing_ids(self):
        rows=json.loads((self.p/'entries_bayna_print46_20261207.json').read_text())['entries']
        self.assertEqual([e['arabic'] for e in rows[4:8]],['اِسْتِغْرَابٌ','اِسْتِغْرَاقٌ','اِسْتَغْرَبَ','اِسْتِغْفَارٌ'])
        self.assertEqual(rows[5]['source_provenance']['cross_reference'],'اسْتَغْرَقَ')
        for fn,key in [('entries.json','l1u11_019'),('entries_advanced_verbs_20261025.json','l4independent_20261025_b_042')]:
            e=self.row(fn,key)
            self.assertEqual(e['example_evidence'].count('printed_source_example'),3)
            self.assertEqual(e['source_provenance']['printed_page'],46)
        e=self.row('entries_level2_11_12.json','l2u11_036')
        self.assertEqual(e['examples_ar'][0],'﴿فَاسْتَغْفَرَ رَبَّهُ وَخَرَّ رَاكِعًا وَأَنَابَ﴾')
        e=self.row('entries_level3_01_02.json','l3u02_033')
        self.assertEqual(e['source_provenance']['continuation'],{'printed_page':46,'pdf_page':50,'column':'left'})
        self.assertEqual(e['example_evidence'].count('printed_source_example'),2)

    def test_left_opening_preserves_cross_refs_and_source_examples(self):
        rows=json.loads((self.p/'entries_bayna_print46_20261207.json').read_text())['entries'][8:13]
        self.assertEqual([e['arabic'] for e in rows],['اِسْتِغْلَالٌ','اِسْتَفَادَ','اِسْتِفَادَةٌ','اِسْتِفْتَاحٌ','اِسْتَفْتَحَ'])
        self.assertEqual(rows[1]['example_evidence'].count('printed_source_example'),2)
        self.assertEqual(rows[2]['source_provenance']['cross_reference'],'اسْتَفَادَ')
        self.assertEqual(rows[-1]['examples_ar'][2],'﴿وَاسْتَفْتَحُوا وَخَابَ كُلُّ جَبَّارٍ عَنِيدٍ﴾')
        self.assertEqual(rows[-1]['example_evidence'].count('printed_source_example'),3)
        e=self.row('entries_verbs_social_20261025.json','editorial_verbs_social_20261025_064')
        self.assertEqual(e['source_provenance']['printed_page'],46)
        self.assertEqual(e['example_evidence'],['printed_source_example','editorial_example_i3rab_reviewed'])

    def test_left_tail_preserves_three_existing_ids_and_excerpt_boundary(self):
        rows=json.loads((self.p/'entries_bayna_print46_20261207.json').read_text())['entries'][13:]
        self.assertEqual([e['arabic'] for e in rows],['اِسْتَفْتَى','اِسْتِفْهَامٌ','اِسْتَفْهَمَ','اِسْتِقَالَةٌ'])
        self.assertEqual(rows[0]['examples_ar'][1],'﴿يَسْتَفْتُونَكَ قُلِ اللَّهُ يُفْتِيكُمْ فِي الْكَلَالَةِ﴾')
        self.assertEqual(rows[1]['source_provenance']['cross_reference'],'اسْتَفْهَمَ')
        self.assertEqual(rows[-1]['source_provenance']['cross_reference'],'اسْتَقَالَ')
        for fn,key in [('entries.json','l2u05_042'),('entries.json','l2u06_039'),('entries_verbs_social_20261025.json','editorial_verbs_social_20261025_106')]:
            e=self.row(fn,key)
            self.assertEqual(e['source_provenance']['printed_page'],46)
            self.assertEqual(e['example_evidence'],['printed_source_example','printed_source_example','editorial_example_i3rab_reviewed'])
