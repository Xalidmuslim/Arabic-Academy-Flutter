"""Printed roles, verified examples, and NFC in the head of page 32."""
import json
import unicodedata as ud
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NAME='assets/data/entries_bayna_print32_20261206.json'

class PrintThirtyTwoNewWork(unittest.TestCase):
    def test_book_headwords_sources_and_hadith_excerpt(self):
        manifest=json.loads((ROOT/'assets/data/corpus_manifest.json').read_text())['files']
        self.assertEqual(manifest.count(NAME),1)
        rows=[e for f in manifest for e in json.loads((ROOT/f).read_text())['entries']]
        for word,i,count in [('إِنْ',1,3),('آنَئِذٍ',2,1),('أَنَا',3,0),('إِنَاءٌ',4,1),('أَنَابَ',5,2),('أَنَارَ',6,1),('أُنَاسٌ',7,2),('آنَافٌ',8,0),('أَنَّبَ',9,1),('أَنْبَأَ',10,2)]:
            with self.subTest(word=word):
                matches=[e for e in rows if e['arabic']==word]
                self.assertEqual([e['id'] for e in matches],[f'bayna_print32_20261206_{i:03}'])
                a=matches[0]
                self.assertEqual((a['source_provenance']['printed_page'],a['source_provenance']['pdf_page']),(32,36))
                self.assertEqual(a['example_evidence'].count('printed_source_example'),count)
                self.assertEqual(len(a['example_evidence']),len(a['examples_ar']))
                for s in [a['arabic'],a['meaning_ar'],a['usage_note_ar'],*a['grammar'],*a['examples_ar']]:
                    self.assertEqual(s,ud.normalize('NFC',s))
                    self.assertNotRegex(s,r'[\u0400-\u04ff]')
                if word=='أَنَا':
                    self.assertNotIn('unresolved_printed_example', a['visual_verification'])
                    excerpt=ud.normalize('NFC','أَنَا سَيِّدُ وَلَدِ آدَمَ وَلَا فَخْرَ.')
                    position=a['examples_ar'].index(excerpt)
                    self.assertEqual(a['example_evidence'][position],'printed_hadith_excerpt')
                    self.assertIn('Ibn Majah 4308',a['source_provenance']['printed_hadith_reference'])
                    self.assertTrue(any('mainId=113943' in url for url in a['sources']))

    def test_right_column_final_headwords_and_stable_id(self):
        manifest=json.loads((ROOT/'assets/data/corpus_manifest.json').read_text())['files']
        rows=[e for f in manifest for e in json.loads((ROOT/f).read_text())['entries']]
        for word,key,printed_count in [
            ('أَنْبَاءٌ','bayna_print32_20261206_011',0),
            ('أَنْبَتَ','editorial_verbs_nature_20261025_062',1),
            ('أَنْبِيَاءُ','bayna_print32_20261206_012',0),
        ]:
            with self.subTest(word=word):
                a=[e for e in rows if e['arabic']==word]
                self.assertEqual([e['id'] for e in a],[key])
                self.assertEqual((a[0]['source_provenance']['printed_page'],a[0]['source_provenance']['pdf_page']),(32,36))
                self.assertEqual(a[0]['example_evidence'].count('printed_source_example'),printed_count)
                self.assertEqual(len(a[0]['example_evidence']),len(a[0]['examples_ar']))
                self.assertTrue(all(ud.normalize('NFC',x)==x for x in a[0]['examples_ar']))

    def test_left_column_pronouns_not_antonyms_and_original_ids(self):
        manifest=json.loads((ROOT/'assets/data/corpus_manifest.json').read_text())['files']
        rows=[e for f in manifest for e in json.loads((ROOT/f).read_text())['entries']]
        for word,key,printed_count in [
            ('أَنْتِ','bayna_print32_20261206_013',1),
            ('أَنْتَ','level1_topic1_052',2),
            ('إِنْتَاجٌ','l2u06_021',0),
        ]:
            with self.subTest(word=word):
                a=[e for e in rows if e['arabic']==word]
                self.assertEqual([e['id'] for e in a],[key])
                self.assertEqual((a[0]['source_provenance']['printed_page'],a[0]['source_provenance']['pdf_page']),(32,36))
                self.assertEqual(a[0]['example_evidence'].count('printed_source_example'),printed_count)
                self.assertTrue(all(ud.normalize('NFC',x)==x for x in a[0]['examples_ar']))
                if word in ('أَنْتِ','أَنْتَ'):
                    self.assertFalse(a[0]['antonyms'])

    def test_left_next_articles_keep_existing_ids_and_source_limits(self):
        manifest=json.loads((ROOT/'assets/data/corpus_manifest.json').read_text())['files']
        rows=[e for f in manifest for e in json.loads((ROOT/f).read_text())['entries']]
        for word,ids,n in [
            ('أَنْتَجَ',['l2u06_034','editorial_verbs_social_20261025_086'],2),
            ('إِنْجَازٌ',['l2u08_007','editorial_time_20261026_069'],0),
            ('أَنْجَبَ',['bayna_print32_20261206_014'],1),
        ]:
            with self.subTest(word=word):
                found=[e for e in rows if e['arabic']==word]
                self.assertEqual([e['id'] for e in found],ids)
                a=found[0]
                self.assertEqual((a['source_provenance']['printed_page'],a['source_provenance']['pdf_page']),(32,36))
                self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
                self.assertEqual(len(a['example_evidence']),len(a['examples_ar']))
                for s in [a['arabic'],a['meaning_ar'],a['usage_note_ar'],*a['grammar'],*a['examples_ar']]:
                    self.assertEqual(s,ud.normalize('NFC',s))
                    self.assertNotRegex(s,r'[\u0400-\u04ff]')
                if word=='أَنْتَجَ':
                    self.assertEqual(a['visual_verification']['unresolved_printed_example'],
                                     'specific_active_use_with_sheep_not_independently_verified')
                    self.assertFalse(any('الشَّاةُ' in s for s in a['examples_ar']))
                if word=='إِنْجَازٌ':
                    self.assertEqual(a['source_provenance']['cross_reference'],'أَنْجَزَ')

    def test_four_more_verbs_preserve_originals_and_print_examples(self):
        manifest=json.loads((ROOT/'assets/data/corpus_manifest.json').read_text())['files']
        rows=[e for f in manifest for e in json.loads((ROOT/f).read_text())['entries']]
        for word,ids,n in [
            ('أَنْجَحَ',['bayna_print32_20261206_015'],1),
            ('أَنْجَدَ',['bayna_print32_20261206_016'],2),
            ('أَنْجَزَ',['l2u08_032','editorial_crafts_20261025_048','editorial_verbs_social_20261025_095'],2),
            ('أَنْجَى',['bayna_print32_20261206_017'],0),
        ]:
            with self.subTest(word=word):
                found=[e for e in rows if e['arabic']==word]
                self.assertEqual([e['id'] for e in found],ids)
                a=found[0]
                self.assertEqual((a['source_provenance']['printed_page'],a['source_provenance']['pdf_page']),(32,36))
                self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
                self.assertEqual(len(a['example_evidence']),len(a['examples_ar']))
                for s in [a['arabic'],a['meaning_ar'],a['usage_note_ar'],*a['grammar'],*a['examples_ar']]:
                    self.assertEqual(s,ud.normalize('NFC',s))
                    self.assertNotRegex(s,r'[\u0400-\u04ff]')
                if word=='أَنْجَى':
                    self.assertEqual(a['source_provenance']['cross_reference'],'نَجَّى')

    def test_last_three_nouns_and_precise_quran_excerpt(self):
        manifest=json.loads((ROOT/'assets/data/corpus_manifest.json').read_text())['files']
        rows=[e for f in manifest for e in json.loads((ROOT/f).read_text())['entries']]
        for word,key,n,cross in [
            ('إِنْجِيلٌ',18,1,None),
            ('أَنْحَاءٌ',19,0,'نَحْوٌ'),
            ('أَنْدِيَةٌ',20,0,'نَادٍ'),
        ]:
            with self.subTest(word=word):
                found=[e for e in rows if e['arabic']==word]
                self.assertEqual([e['id'] for e in found],[f'bayna_print32_20261206_{key:03}'])
                a=found[0]
                self.assertEqual((a['source_provenance']['printed_page'],a['source_provenance']['pdf_page']),(32,36))
                self.assertEqual(a['example_evidence'].count('printed_source_example'),n)
                self.assertEqual(a['source_provenance'].get('cross_reference'),cross)
                for s in [a['arabic'],a['meaning_ar'],a['usage_note_ar'],*a['grammar'],*a['examples_ar']]:
                    self.assertEqual(s,ud.normalize('NFC',s))
                    self.assertNotRegex(s,r'[\u0400-\u04ff]')
                if n:
                    self.assertTrue(a['examples_ar'][0].endswith('وَآتَيْنَاهُ الْإِنْجِيلَ﴾'))
                    self.assertNotIn('وَجَعَلْنَا',a['examples_ar'][0])
