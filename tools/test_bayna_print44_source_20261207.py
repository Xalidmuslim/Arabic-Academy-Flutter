import json
from pathlib import Path
import unittest
import unicodedata as ud

class Print44(unittest.TestCase):
    def test_manifest_standalone_order_and_examples_evidence(self):
        p=Path('assets/data')
        f=p/'entries_bayna_print44_20261207.json'
        self.assertIn(str(f),json.loads((p/'corpus_manifest.json').read_text())['files'])
        new=json.loads(f.read_text())['entries'][:5]
        self.assertEqual([d['arabic'] for d in new], [ud.normalize('NFC',w) for w in ['اِزْدِهَارٌ','اِزْدَهَرَ','اِزْدِيَادٌ','اِسْتَأْثَرَ','اِسْتَأْذَنَ']])
        for e,n in zip(new,[0,2,0,1,2]):
            self.assertEqual((e['source_provenance']['printed_page'],e['source_provenance']['pdf_page']),(44,48))
            self.assertEqual(e['example_evidence'].count('printed_source_example'),n)
        self.assertEqual(new[0]['source_provenance']['cross_reference'],'ازْدَهَرَ')
        self.assertEqual(new[2]['source_provenance']['cross_reference'],'ازْدَادَ')
        self.assertEqual(new[4]['examples_ar'][-1],'﴿وَيَسْتَأْذِنُ فَرِيقٌ مِنْهُمْ﴾')

    def test_rental_and_hiring_both_existing_ids_and_examples(self):
        p=Path('assets/data')
        for f,k,phrase in [('entries.json','l1u3_030','شَقَّةً'),('entries_verbs_social_20261025.json','editorial_verbs_social_20261025_067','سَيَّارَةً')]:
            row=next(e for e in json.loads((p/f).read_text())['entries'] if e['id']==k)
            self.assertEqual(row['source_provenance']['printed_page'],44)
            self.assertEqual(len(row['additional_meanings_ar']),1)
            self.assertEqual(row['example_evidence'],['printed_source_example','printed_source_example','editorial_example_i3rab_reviewed'])
            self.assertIn(ud.normalize('NFC',phrase),row['examples_ar'][-1])

    def test_right_column_tail_and_cross_column_example(self):
        p=Path('assets/data')
        rows=json.loads((p/'entries_bayna_print44_20261207.json').read_text())['entries'][5:8]
        self.assertEqual([r['arabic'] for r in rows], [ud.normalize('NFC',w) for w in ['اِسْتَأْصَلَ','اِسْتَبَدَّ','اِسْتَبْقَى']])
        self.assertEqual(rows[1]['example_evidence'][0],'printed_excerpt_visually_checked')
        self.assertEqual(rows[2]['source_provenance']['continuation'],{'printed_page':44,'pdf_page':48,'column':'left'})
        self.assertEqual(rows[2]['examples_ar'][1],'زَارَنِي أَحَدُ إِخْوَانِي فَاسْتَبْقَيْتُهُ عِنْدِي فِي الْبَيْتِ.')
        r=next(e for e in json.loads((p/'entries_advanced_verbs_20261025.json').read_text())['entries'] if e['id']=='l4independent_20261025_b_045')
        self.assertEqual(r['example_evidence'],['printed_source_example','printed_source_example','editorial_example_i3rab_reviewed'])

    def test_left_opening_uses_existing_ids_without_duplicate_records(self):
        p=Path('assets/data')
        files=json.loads((p/'corpus_manifest.json').read_text())['files']
        expected={'استثمار':4,'استثمر':1,'استثناء':6,'استثنى':1}
        actual=dict.fromkeys(expected,0)
        for f in files:
            for e in json.loads(Path(f).read_text())['entries']:
                plain=''.join(c for c in e['arabic'] if ud.category(c)!='Mn')
                if plain not in expected:
                    continue
                actual[plain]+=1
                self.assertEqual(e['source_provenance']['printed_page'],44,e['id'])
                self.assertEqual(e['source_provenance']['pdf_page'],48,e['id'])
                self.assertEqual(len(e['example_evidence']),len(e['examples_ar']),e['id'])
                self.assertEqual(e['example_evidence'][-1],'editorial_example_i3rab_reviewed',e['id'])
                self.assertEqual(e['example_evidence'].count('printed_source_example'),{'استثمر':2,'استثنى':1}.get(plain,0))
        self.assertEqual(actual,expected)

    def test_left_middle_arabic_and_original_examples(self):
        p=Path('assets/data')
        rows=json.loads((p/'entries_bayna_print44_20261207.json').read_text())['entries'][8:12]
        self.assertEqual([e['arabic'] for e in rows],[ud.normalize('NFC',x) for x in ['اِسْتَجَابَ','اِسْتَحَدَّ','اِسْتِحْدَادٌ','اِسْتَحَلَّ']])
        self.assertEqual(rows[0]['examples_ar'][:2],['﴿فَاسْتَجَابَ لَكُمْ أَنِّي مُمِدُّكُمْ﴾','﴿فَلْيَسْتَجِيبُوا لِي﴾'])
        self.assertEqual(rows[2]['source_provenance']['cross_reference'],'اسْتَحَدَّ')
        old=next(e for e in json.loads((p/'entries_level2_07_08.json').read_text())['entries'] if e['id']=='l2u08_034')
        self.assertEqual(old['source_provenance']['printed_page'],44)
        self.assertEqual(old['example_evidence'].count('printed_source_example'),3)
        self.assertEqual(old['examples_ar'][-1],'اسْتَحَقَّتِ الْفَائِزَةُ التَّكْرِيمَ.')

    def test_page_end_keeps_source_boundary_and_old_ids(self):
        p=Path('assets/data')
        rows=json.loads((p/'entries_bayna_print44_20261207.json').read_text())['entries'][12:14]
        self.assertEqual([e['arabic'] for e in rows],['اِسْتَخَارَ','اِسْتِخْدَامٌ'])
        original=next(e for e in json.loads((p/'entries.json').read_text())['entries'] if e['id']=='l2u04_042')
        self.assertEqual(original['source_provenance']['continuation'],{'printed_page':45,'pdf_page':49,'column':'right'})
        self.assertTrue(original['examples_ar'][1].endswith('السِّلْمِيَّةِ عَمَلٌ طَيِّبٌ.'))
        self.assertIn('أَسْتَخْدِمُ الْحَاسُوبَ فِي الْعَمَلِ.',original['examples_ar'])
        original=next(e for e in json.loads((p/'entries_verbs_social_20261025.json').read_text())['entries'] if e['id']=='editorial_verbs_social_20261025_046')
        self.assertEqual(original['source_provenance']['printed_gloss_scope'],'preserving_life_only')
        self.assertEqual(original['examples_ar'][1],'﴿وَنَسْتَحْيِي نِسَاءَهُمْ﴾')
        self.assertTrue(original['meaning_ar'].startswith('خَجِلَ'))
