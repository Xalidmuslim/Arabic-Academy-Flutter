"""Printed p. 33 headwords, example boundaries and lemma/article provenance."""
import unittest
import unicodedata as ud
import json
from pathlib import Path

class Print33Test(unittest.TestCase):
    def test_top_right(self):
        files=json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        self.assertEqual(files.count('assets/data/entries_bayna_print33_20261206.json'),1)
        rows=[e for f in files for e in json.loads(Path(f).read_text())['entries']]
        for i,w,printed,last in [(1,'إِنْذَارٌ',1,''),(2,'آنَذَاكَ',1,''),(3,'أَنْذَرَ',2,'يَأْتِيهِمُ الْعَذَابُ﴾'),(4,'أَنْزَلَ',2,'مِنْهُ آيَاتٌ مُحْكَمَاتٌ﴾')]:
            with self.subTest(word=w):
                matched=[e for e in rows if e['arabic']==w]
                self.assertEqual([e['id'] for e in matched],[f'bayna_print33_20261206_{i:03}'])
                a=matched[0]
                self.assertEqual((a['source_provenance']['printed_page'],a['source_provenance']['pdf_page']),(33,37))
                self.assertEqual(a['example_evidence'].count('printed_source_example'),printed)
                self.assertEqual(len(a['example_evidence']),len(a['examples_ar']))
                if last:self.assertTrue(a['examples_ar'][printed-1].endswith(last))
                for s in [a['arabic'],a['meaning_ar'],*a['examples_ar'],*a['grammar'],a['usage_note_ar']]:
                    self.assertEqual(s,ud.normalize('NFC',s))
                    self.assertNotRegex(s,r'[\u0400-\u04ff]')

    def test_distinct_hamza_forms_and_nasab(self):
        rows=json.loads(Path('assets/data/entries_bayna_print33_20261206.json').read_text())['entries']
        for i,word,n in [(5,'آنَسَ',2),(6,'أَنِسَ',1),(7,'أَنْسَابٌ',0)]:
            with self.subTest(word=word):
                match=[e for e in rows if e['arabic']==word]
                self.assertEqual([e['id'] for e in match],[f'bayna_print33_20261206_{i:03}'])
                a=match[0]
                self.assertEqual((a['source_provenance']['printed_page'],a['source_provenance']['pdf_page']),(33,37))
                self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
                for s in [a['arabic'],a['meaning_ar'],*a['examples_ar'],*a['grammar'],a['usage_note_ar']]:
                    self.assertEqual(s,ud.normalize('NFC',s))
                    self.assertNotRegex(s,r'[\u0400-\u04ff]')
                if i==5:
                    self.assertIn('يُؤْنِسُ',' '.join(a['grammar']))
                    self.assertIn('يُؤَانِسُ',' '.join(a['grammar']))
                    self.assertTrue(a['examples_ar'][1].endswith('آتِيكُمْ مِنْهَا بِخَبَرٍ﴾'))
                if i==6:self.assertIn('unresolved_printed_masdar',a['visual_verification'])
                if i==7:self.assertEqual(a['source_provenance']['cross_reference'],'نَسَبٌ')

    def test_bottom_right_and_original_human_id(self):
        files=json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        rows=[e for f in files for e in json.loads(Path(f).read_text())['entries']]
        for key,word,n in [('l3u09_015','إِنْسَانٌ',1),('bayna_print33_20261206_008','إِنْسَانِيَّةٌ',1),('bayna_print33_20261206_009','أَنْسِجَةٌ',0),('bayna_print33_20261206_010','أَنْسَى',2)]:
            with self.subTest(word=word):
                match=[e for e in rows if e['arabic']==word]
                self.assertEqual([e['id'] for e in match],[key])
                a=match[0]
                self.assertEqual((a['source_provenance']['printed_page'],a['source_provenance']['pdf_page']),(33,37))
                self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
                for s in [a['arabic'],a['meaning_ar'],*a['examples_ar'],*a['grammar'],a['usage_note_ar']]:
                    self.assertEqual(s,ud.normalize('NFC',s))
                    self.assertNotRegex(s,r'[\u0400-\u04ff]')
                if n==2:self.assertTrue(a['examples_ar'][1].endswith('أَنْ أَذْكُرَهُ﴾'))

    def test_first_left_and_attribution_boundary(self):
        rows=json.loads(Path('assets/data/entries_bayna_print33_20261206.json').read_text())['entries']
        words=[('أَنْشَأَ',3,None),('إِنْشَاءٌ',1,'أَنْشَأَ'),('إِنْشَادٌ',0,'أَنْشَدَ'),('أَنْشَدَ',1,None)]
        for i,(word,n,cross) in enumerate(words,11):
            with self.subTest(word=word):
                matches=[e for e in rows if e['arabic']==word]
                self.assertEqual([e['id'] for e in matches],[f'bayna_print33_20261206_{i:03}'])
                a=matches[0]
                self.assertEqual((a['source_provenance']['printed_page'],a['source_provenance']['pdf_page']),(33,37))
                self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
                self.assertEqual(a['source_provenance'].get('cross_reference'),cross)
                if i==11:self.assertTrue(a['examples_ar'][2].endswith('مِنْ نَفْسٍ وَاحِدَةٍ﴾'))
                if i==12:self.assertEqual(a['source_provenance']['printed_example_at_headword'],'أَنْشَأَ')
                if i==14:
                    self.assertIn('unresolved_printed_example',a['visual_verification'])
                    self.assertFalse(any('الْبَدْرُ' in s for s in a['examples_ar']))
                for s in [a['arabic'],a['meaning_ar'],*a['examples_ar'],*a['grammar'],a['usage_note_ar']]:
                    self.assertEqual(s,ud.normalize('NFC',s))
                    self.assertNotRegex(s,r'[\u0400-\u04ff]')

    def test_middle_left_and_confirmed_variant_evidence(self):
        files=json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        rows=[e for f in files for e in json.loads(Path(f).read_text())['entries']]
        targets=[('أَنْشِطَةٌ','bayna_print33_20261206_015',0),('أَنْصَارٌ','bayna_print33_20261206_016',0),('أَنْصَتَ','bayna_print33_20261206_017',2),('أَنْصَفَ','l3u09_027',1)]
        for word,key,n in targets:
            with self.subTest(word=word):
                match=[e for e in rows if e['arabic']==word]
                self.assertEqual([e['id'] for e in match],[key])
                a=match[0]
                self.assertEqual((a['source_provenance']['printed_page'],a['source_provenance']['pdf_page']),(33,37))
                self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
                self.assertTrue(all(ud.normalize('NFC',x)==x for x in a['examples_ar']))
                if n==2:self.assertTrue(a['examples_ar'][1].endswith('لَعَلَّكُمْ تُرْحَمُونَ﴾'))
        anis=next(e for e in rows if e['id']=='bayna_print33_20261206_006')
        self.assertIn('unresolved_printed_masdar',anis['visual_verification'])
        self.assertIn('أَنِسَ يَأْنَسُ أُنْسًا',anis['usage_note_ar'])

    def test_end_of_page_and_continued_examples(self):
        rows=json.loads(Path('assets/data/entries_bayna_print33_20261206.json').read_text())['entries']
        for i,word,n in [(18,'أَنْضَجَ',1),(19,'أَنْطَقَ',2),(20,'أَنْظَارٌ',0),(21,'أَنْعَمَ',3)]:
            with self.subTest(word=word):
                match=[e for e in rows if e['arabic']==word]
                self.assertEqual([e['id'] for e in match],[f'bayna_print33_20261206_{i:03}'])
                a=match[0]
                self.assertEqual((a['source_provenance']['printed_page'],a['source_provenance']['pdf_page']),(33,37))
                self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
                self.assertEqual(len(a['example_evidence']),len(a['examples_ar']))
                self.assertTrue(all(ud.normalize('NFC',x)==x for x in a['examples_ar']))
                if i==19:self.assertTrue(a['examples_ar'][1].endswith('أَنْطَقَ كُلَّ شَيْءٍ﴾'))
                if i==21:
                    self.assertEqual(a['source_provenance']['printed_continuation'],{'printed_page':34,'pdf_page':38})
                    self.assertTrue(a['examples_ar'][1].endswith('أَنْعَمْتَ عَلَيْهِمْ﴾'))
                    self.assertTrue(a['examples_ar'][2].endswith('وَنَأَى بِجَانِبِهِ﴾'))
