"""Printed p. 35: verified headings, forms and example attribution."""
import json
from pathlib import Path
import unicodedata
import unittest


class Print35Test(unittest.TestCase):
    def test_right_start(self):
        manifest = json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        rows = [e for p in manifest for e in json.loads(Path(p).read_text())['entries']]
        targets = [
            ('أَهْدَامٌ', 'هِدْمٌ', 0),
            ('أَهْدَرَ', None, 3),
            ('أَهْدَى', None, 1),
        ]
        for n, (word, xref, printed) in enumerate(targets, 1):
            with self.subTest(word=word):
                match = [e for e in rows if e['arabic'] == word]
                self.assertEqual([e['id'] for e in match], [f'bayna_print35_20261206_{n:03}'])
                a = match[0]
                self.assertEqual((a['source_provenance']['printed_page'], a['source_provenance']['pdf_page']), (35, 39))
                self.assertEqual(a['source_provenance'].get('cross_reference'), xref)
                self.assertEqual(a['example_evidence'].count('printed_source_example'), printed)
                for s in [a['arabic'], a['meaning_ar'], *a['examples_ar'], *a['grammar'], a['usage_note_ar']]:
                    self.assertEqual(s, unicodedata.normalize('NFC', s))
                    self.assertNotRegex(s, r'[\u0400-\u04ff]')
        hedar = next(e for e in rows if e['arabic'] == 'أَهْدَرَ')
        self.assertIn('أَهْدَرَ الْغَنِيُّ مَالَهُ.', hedar['examples_ar'])
        self.assertIn('الْإِسْرَافُ فِي الْمَالِ إِهْدَارٌ لِثَرْوَةِ الْأُمَّةِ.', hedar['examples_ar'])
        self.assertEqual(next(e for e in rows if e['arabic'] == 'أَهْدَى')['examples_ar'][0],
                         'أَهْدَانِي أَبِي كِتَابًا مُفِيدًا.')

    def test_family_greeting_and_crescent(self):
        rows = json.loads(Path('assets/data/entries_bayna_print35_20261206.json').read_text())['entries']
        expected = [('أَهْلٌ',3,None),('أَهْلًا',1,None),('أَهِلَّةٌ',0,'هِلَالٌ')]
        for i,(word,n,xref) in enumerate(expected,4):
            a=rows[i-1]
            self.assertEqual((a['id'],a['arabic']), (f'bayna_print35_20261206_{i:03}',word))
            self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
            self.assertEqual(a['source_provenance'].get('cross_reference'),xref)
            for s in a['examples_ar']:
                self.assertEqual(s,unicodedata.normalize('NFC',s))
                self.assertNotRegex(s,r'[\u0400-\u04ff]')
        self.assertIn('﴿إِنَّ ذَلِكَ لَحَقٌّ تَخَاصُمُ أَهْلِ النَّارِ﴾',rows[3]['examples_ar'])
        self.assertIn('﴿فَأَنْجَيْنَاهُ وَأَهْلَهُ إِلَّا امْرَأَتَهُ كَانَتْ مِنَ الْغَابِرِينَ﴾',rows[3]['examples_ar'])

    def test_importance_and_stable_neglect_ids(self):
        manifest=json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        rows=[e for f in manifest for e in json.loads(Path(f).read_text())['entries']]
        targets=[('أَهَمُّ','bayna_print35_20261206_007',2),('إِهْمَالٌ','editorial_procedures_20261025_019',0),('أَهْمَلَ','l2u10_027',2)]
        for word,card_id,printed in targets:
            match=[e for e in rows if e['arabic']==word]
            self.assertEqual([e['id'] for e in match],[card_id])
            self.assertEqual(match[0]['source_provenance']['printed_page'],35)
            self.assertEqual(match[0]['example_evidence'].count('printed_source_example'),printed)
            for s in match[0]['examples_ar']:
                self.assertEqual(s,unicodedata.normalize('NFC',s))
        self.assertIn('سَأَقُومُ بِعَمَلِ الْأَهَمِّ فَالْمُهِمِّ.',next(e for e in rows if e['arabic']=='أَهَمُّ')['examples_ar'])

    def test_right_end_cross_column(self):
        rows=json.loads(Path('assets/data/entries_bayna_print35_20261206.json').read_text())['entries']
        expected=[('أَهَمِّيَّةٌ',2,None),('أَهْوَالٌ',0,'هَوْلٌ'),('أَهْوَجُ',1,None),('أَهْوَنُ',2,None)]
        for i,(word,n,xref) in enumerate(expected,8):
            a=rows[i-1]
            self.assertEqual((a['id'],a['arabic']), (f'bayna_print35_20261206_{i:03}',word))
            self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
            self.assertEqual(a['source_provenance'].get('cross_reference'),xref)
            for s in a['examples_ar']:
                self.assertEqual(s,unicodedata.normalize('NFC',s))
                self.assertNotRegex(s,r'[\u0400-\u04ff]')
        self.assertIn('بَدَلًا مِنْ أَنْ يَمْشِيَ فِي النَّارِ.', rows[10]['examples_ar'][0])
        self.assertTrue(rows[10]['examples_ar'][1].endswith('وَهُوَ أَهْوَنُ عَلَيْهِ﴾'))

    def test_left_start(self):
        rows=json.loads(Path('assets/data/entries_bayna_print35_20261206.json').read_text())['entries']
        expected=[('أَهْيَفُ',1,None),('أَوْ',3,None),('أَوَائِلُ',0,'أَوَّلُ'),('أَوَاقٍ',0,'أُوقِيَّةٌ'),('أَوَامِرُ',0,'أَمْرٌ')]
        for i,(word,n,xref) in enumerate(expected,12):
            a=rows[i-1]
            self.assertEqual((a['id'],a['arabic']), (f'bayna_print35_20261206_{i:03}',word))
            self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
            self.assertEqual(a['source_provenance'].get('cross_reference'),xref)
            for s in a['examples_ar']:
                self.assertEqual(s,unicodedata.normalize('NFC',s))
                self.assertNotRegex(s,r'[\u0400-\u04ff]')
        self.assertIn('﴿وَأَرْسَلْنَاهُ إِلَى مِائَةِ أَلْفٍ أَوْ يَزِيدُونَ﴾',rows[12]['examples_ar'])

    def test_homographs_and_print_error(self):
        rows=json.loads(Path('assets/data/entries_bayna_print35_20261206.json').read_text())['entries']
        expected=[('أَوَانٌ',2,None),('أَوَانٍ',0,'إِنَاءٌ'),('أَوْبِئَةٌ',0,'وَبَاءٌ'),('أَوْبَاشٌ',1,None)]
        for i,(word,n,xref) in enumerate(expected,17):
            a=rows[i-1]
            self.assertEqual((a['id'],a['arabic']), (f'bayna_print35_20261206_{i:03}',word))
            self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
            self.assertEqual(a['source_provenance'].get('cross_reference'),xref)
            for s in a['examples_ar']:
                self.assertEqual(s,unicodedata.normalize('NFC',s))
                self.assertNotRegex(s,r'[\u0400-\u04ff]')
        self.assertEqual(rows[16]['visual_verification']['status'],'printed_number_direction_discrepancy')
        self.assertIn('جَمْعُهُ «آوِنَةٌ»',' '.join(rows[16]['grammar']))

    def test_four_left_plural_crossrefs(self):
        rows=json.loads(Path('assets/data/entries_bayna_print35_20261206.json').read_text())['entries']
        expected=[('أَوْتَادٌ','وَتِدٌ'),('أَوْتَارٌ','وَتَرٌ'),('أَوْثَانٌ','وَثَنٌ'),('أَوْجَاعٌ','وَجَعٌ')]
        for i,(word,xref) in enumerate(expected,21):
            a=rows[i-1]
            self.assertEqual((a['id'],a['arabic']), (f'bayna_print35_20261206_{i:03}',word))
            self.assertNotIn('printed_source_example',a['example_evidence'])
            self.assertEqual(a['source_provenance']['cross_reference'],xref)
            for s in a['examples_ar']:
                self.assertEqual(s,unicodedata.normalize('NFC',s))

    def test_final_verbs_and_size(self):
        rows=json.loads(Path('assets/data/entries_bayna_print35_20261206.json').read_text())['entries']
        self.assertEqual(len(rows),27)
        for i,(word,n) in enumerate([('أَوْجَبَ',2),('أَوْجَدَ',2),('أَوْجَزَ',1)],25):
            a=rows[i-1]
            self.assertEqual((a['id'],a['arabic']), (f'bayna_print35_20261206_{i:03}',word))
            self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
            for s in a['examples_ar']:
                self.assertEqual(s,unicodedata.normalize('NFC',s))
                self.assertNotRegex(s,r'[\u0400-\u04ff]')
        self.assertEqual(rows[24]['source_provenance']['see_also'],'وَجَبَ')
        self.assertEqual(rows[26]['examples_ar'][0],'أَلْقَى الْمُعَلِّمُ مُحَاضَرَةً أَوْجَزَ فِيهَا.')
