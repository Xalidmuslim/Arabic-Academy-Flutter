"""Printed p. 36: distinguish revelation, neck vessels and deposit."""
import json
from pathlib import Path
import unicodedata
import unittest


class Print36Test(unittest.TestCase):
    def test_right_start(self):
        manifest=json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        rows=[e for f in manifest for e in json.loads(Path(f).read_text())['entries']]
        targets=[('أَوْحَى',3,None),('أَوْدَاجٌ',0,'وَدَجٌ'),('أَوْدَعَ',2,None)]
        for n,(word,printed,xref) in enumerate(targets,1):
            with self.subTest(word=word):
                match=[e for e in rows if e['arabic']==word]
                self.assertEqual([e['id'] for e in match],[f'bayna_print36_20261206_{n:03}'])
                a=match[0]
                self.assertEqual((a['source_provenance']['printed_page'],a['source_provenance']['pdf_page']),(36,40))
                self.assertEqual(a['example_evidence'].count('printed_source_example'),printed)
                self.assertEqual(a['source_provenance'].get('cross_reference'),xref)
                for s in a['examples_ar'] + [a['usage_note_ar']]:
                    self.assertEqual(s,unicodedata.normalize('NFC',s))
                    self.assertNotRegex(s,r'[\u0400-\u04ff]')
        wahey=next(e for e in rows if e['arabic']=='أَوْحَى')
        self.assertTrue(wahey['examples_ar'][0].endswith('مِنَ الْجِبَالِ بُيُوتًا﴾'))
        self.assertTrue(wahey['examples_ar'][1].endswith('بُكْرَةً وَعَشِيًّا﴾'))
        self.assertEqual(wahey['examples_ar'][2],'﴿فَأَوْحَى إِلَى عَبْدِهِ مَا أَوْحَى﴾')

    def test_right_three_more(self):
        rows=json.loads(Path('assets/data/entries_bayna_print36_20261206.json').read_text())['entries']
        expected=[('أَوْدَى',1,None),('أَوْدِيَةٌ',0,'وَادٍ'),('أَوْرَاقٌ',0,'وَرَقَةٌ')]
        for i,(word,n,xref) in enumerate(expected,4):
            a=rows[i-1]
            self.assertEqual((a['id'],a['arabic']), (f'bayna_print36_20261206_{i:03}',word))
            self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
            self.assertEqual(a['source_provenance'].get('cross_reference'),xref)
            for s in a['examples_ar']:
                self.assertEqual(s,unicodedata.normalize('NFC',s))
                self.assertNotRegex(s,r'[\u0400-\u04ff]')
        self.assertIn('تَنَاوَلَ الْمُخَدِّرَاتِ فَأَوْدَتْ بِحَيَاتِهِ.',rows[3]['examples_ar'])

    def test_right_plurals_of_hip_monitor_and_swelling(self):
        rows=json.loads(Path('assets/data/entries_bayna_print36_20261206.json').read_text())['entries']
        expected=[('أَوْرَاكٌ','وَرِكٌ'),('أَوْرَالٌ','وَرَلٌ'),('أَوْرَامٌ','وَرَمٌ')]
        for i,(word,xref) in enumerate(expected,7):
            a=rows[i-1]
            self.assertEqual((a['id'],a['arabic']), (f'bayna_print36_20261206_{i:03}',word))
            self.assertEqual(a['source_provenance']['cross_reference'],xref)
            self.assertNotIn('printed_source_example',a['example_evidence'])
            for s in a['examples_ar']:
                self.assertEqual(s,unicodedata.normalize('NFC',s))
                self.assertNotRegex(s,r'[\u0400-\u04ff]')

    def test_right_verb_veins_and_two_homographs(self):
        rows=json.loads(Path('assets/data/entries_bayna_print36_20261206.json').read_text())['entries']
        expected=[('أَوْرَدَ',2,None),('أَوْرِدَةٌ',0,'وَرِيدٌ'),('أَوْرَقُ',1,None),('أَوْرَقَ',1,None)]
        for i,(word,n,xref) in enumerate(expected,10):
            a=rows[i-1]
            self.assertEqual((a['id'],a['arabic']), (f'bayna_print36_20261206_{i:03}',word))
            self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
            self.assertEqual(a['source_provenance'].get('cross_reference'),xref)
            for s in a['examples_ar']:
                self.assertEqual(s,unicodedata.normalize('NFC',s))
                self.assertNotRegex(s,r'[\u0400-\u04ff]')
        self.assertIn('﴿فَأَوْرَدَهُمُ النَّارَ﴾',rows[9]['examples_ar'])
        self.assertEqual(rows[12]['visual_verification']['status'],'printed_secondary_masdar_unconfirmed')

    def test_right_end_and_left_start(self):
        rows=json.loads(Path('assets/data/entries_bayna_print36_20261206.json').read_text())['entries']
        expected=[('أُورُوبَّا',0,None),('أَوْزَانٌ',0,'وَزْنٌ'),('أَوْسَاخٌ',0,'وَسَخٌ'),('أَوْسَاطٌ',0,'وَسَطٌ'),('أَوْسَعُ',2,None)]
        for i,(word,n,xref) in enumerate(expected,14):
            a=rows[i-1]
            self.assertEqual((a['id'],a['arabic']), (f'bayna_print36_20261206_{i:03}',word))
            self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
            self.assertEqual(a['source_provenance'].get('cross_reference'),xref)
            for s in a['examples_ar']:
                self.assertEqual(s,unicodedata.normalize('NFC',s))
                self.assertNotRegex(s,r'[\u0400-\u04ff]')
        self.assertIn('رَحْمَةُ اللَّهِ أَوْسَعُ مِنْ كُلِّ شَيْءٍ.',rows[17]['examples_ar'])

    def test_left_awards_sashes_proximity_and_joints(self):
        rows=json.loads(Path('assets/data/entries_bayna_print36_20261206.json').read_text())['entries']
        expected=[('أَوْسِمَةٌ',0,'وِسَامٌ'),('أَوْشِحَةٌ',0,'وِشَاحٌ'),('أَوْشَكَ',1,None),('أَوْصَالٌ',0,'وَصْلٌ')]
        for i,(word,n,xref) in enumerate(expected,19):
            a=rows[i-1]
            self.assertEqual((a['id'],a['arabic']), (f'bayna_print36_20261206_{i:03}',word))
            self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
            self.assertEqual(a['source_provenance'].get('cross_reference'),xref)
            for s in a['examples_ar']:
                self.assertEqual(s,unicodedata.normalize('NFC',s))
                self.assertNotRegex(s,r'[\u0400-\u04ff]')
        self.assertIn('أَوْشَكَ الْغَائِبُ أَنْ يَحْضُرَ.',rows[20]['examples_ar'])
        self.assertEqual(rows[20]['visual_verification']['status'],'printed_masdar_unconfirmed')

    def test_left_verbs_and_nested_receipt_keep_older_ids(self):
        manifest=json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        rows=[e for f in manifest for e in json.loads(Path(f).read_text())['entries']]
        targets=[('أَوْصَدَ','editorial_verbs_home_20261025_049',1),('أَوْصَلَ','bayna_print36_20261206_023',1),('أَوْصَى','l3u15_029',2),('إِيصَالٌ','editorial_daily_society_20261025_051',1)]
        for word,card_id,printed in targets:
            a=next(e for e in rows if e['id']==card_id)
            self.assertEqual(a['arabic'],word)
            self.assertEqual(a['source_provenance']['printed_page'],36)
            self.assertEqual(a['example_evidence'].count('printed_source_example'),printed)
            for s in a['examples_ar']:
                self.assertEqual(s,unicodedata.normalize('NFC',s))
        receipt=next(e for e in rows if e['id']=='editorial_daily_society_20261025_051')
        self.assertEqual(receipt['source_provenance']['evidence_scope'],'printed_nested_nominal_subentry')
        self.assertEqual(receipt['source_provenance']['parent_printed_headword'],'أَوْصَلَ')
        self.assertTrue(any(e['id']=='ind_noun_commerce_20261026_059' for e in rows))
        awsa=next(e for e in rows if e['id']=='l3u15_029')
        self.assertIn('﴿وَأَوْصَانِي بِالصَّلَاةِ وَالزَّكَاةِ مَا دُمْتُ حَيًّا﴾',awsa['examples_ar'])

    def test_left_end_and_next_page_merge(self):
        rows=json.loads(Path('assets/data/entries_bayna_print36_20261206.json').read_text())['entries']
        self.assertEqual(len(rows),30)
        expected=[('أَوْضَاعٌ',0,'وَضْعٌ'),('أَوْطَارٌ',0,'وَطَرٌ'),('أَوْطَانٌ',0,'وَطَنٌ'),('أَوْعَزَ',1,None),('أَوْعِيَةٌ',0,'وِعَاءٌ'),('أَوْغَادٌ',0,'وَغْدٌ'),('أَوْغَرَ',2,None)]
        for i,(word,n,xref) in enumerate(expected,24):
            a=rows[i-1]
            self.assertEqual((a['id'],a['arabic']), (f'bayna_print36_20261206_{i:03}',word))
            self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
            self.assertEqual(a['source_provenance'].get('cross_reference'),xref)
            for s in a['examples_ar']:
                self.assertEqual(s,unicodedata.normalize('NFC',s))
                self.assertNotRegex(s,r'[\u0400-\u04ff]')
        self.assertEqual(rows[29]['source_provenance']['continued_on_printed_page'],37)
        self.assertEqual(rows[29]['source_provenance']['continued_on_pdf_page'],41)
        self.assertIn('لَا تُوغِرْ صَدْرَ زَمِيلِي عَلَيَّ.',rows[29]['examples_ar'])
