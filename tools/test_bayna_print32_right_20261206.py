"""Printed roles, verified examples, and NFC in the head of page 32."""
import json
import unicodedata as ud
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NAME='assets/data/entries_bayna_print32_20261206.json'

class PrintThirtyTwoNewWork(unittest.TestCase):
    def test_book_headwords_sources_and_hadith_gap(self):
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
                    self.assertEqual(a['visual_verification']['unresolved_printed_example'],
                                     'hadith_wording_not_matched_to_verified_transmission')
                    self.assertFalse(any('وَلَدِ' in x for x in a['examples_ar']))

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
