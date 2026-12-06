"""Printed p. 34: preserved nose ID and distinct breathing and self plurals."""
import json
from pathlib import Path
import unicodedata
import unittest


class Print34Test(unittest.TestCase):
    def test_first_right(self):
        manifest = json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        rows = [e for p in manifest for e in json.loads(Path(p).read_text())['entries']]
        targets = [
            ('أَنْفٌ', 'l1u15_003', None),
            ('أَنْفَاسٌ', 'bayna_print34_20261206_001', 'نَفَسٌ'),
            ('إِنْفَاقٌ', 'bayna_print34_20261206_002', 'أَنْفَقَ'),
            ('أَنْفُسٌ', 'bayna_print34_20261206_003', 'نَفْسٌ'),
        ]
        for word, card_id, xref in targets:
            with self.subTest(word=word):
                match = [e for e in rows if e['arabic'] == word]
                self.assertEqual([e['id'] for e in match], [card_id])
                entry = match[0]
                prov = entry['source_provenance']
                self.assertEqual((prov['printed_page'], prov['pdf_page']), (34, 38))
                self.assertEqual(prov.get('cross_reference'), xref)
                self.assertEqual(entry['example_evidence'].count('printed_source_example'), int(xref is None))
                if xref is None:
                    self.assertTrue(entry['examples_ar'][0].endswith('وَالْأَنْفَ بِالْأَنْفِ﴾'))
                for s in [entry['meaning_ar'], *entry['examples_ar'], *entry['grammar'], entry['usage_note_ar']]:
                    self.assertEqual(s, unicodedata.normalize('NFC', s))
                    self.assertNotRegex(s, r'[\u0400-\u04ff]')

    def test_middle_right(self):
        manifest = json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        rows = [e for p in manifest for e in json.loads(Path(p).read_text())['entries']]
        targets = [
            ('أَنْفَقَ', ['l2u03_041', 'editorial_verbs_social_20261025_079'], 3, 'خَشْيَةَ الْإِنْفَاقِ﴾'),
            ('أَنْقَاضٌ', ['bayna_print34_20261206_004'], 1, 'الْأَنْقَاضُ.'),
            ('أَنْقَذَ', ['editorial_verbs_social_20261025_031'], 2, 'فَأَنْقَذَكُمْ مِنْهَا﴾'),
            ('أَنْكَحَ', ['bayna_print34_20261206_005'], 1, 'الْأَيَامَى مِنْكُمْ﴾'),
        ]
        for word, ids, n, ending in targets:
            with self.subTest(word=word):
                match = [e for e in rows if e['arabic'] == word]
                self.assertEqual([e['id'] for e in match], ids)
                a = match[0]
                self.assertEqual((a['source_provenance']['printed_page'], a['source_provenance']['pdf_page']), (34, 38))
                self.assertEqual(a['example_evidence'].count('printed_source_example'), n)
                self.assertTrue(a['examples_ar'][n-1].endswith(ending))
                for s in [a['meaning_ar'], *a['examples_ar'], *a['grammar'], a['usage_note_ar']]:
                    self.assertEqual(s, unicodedata.normalize('NFC', s))
                    self.assertNotRegex(s, r'[\u0400-\u04ff]')

    def test_end_right_and_cross_column(self):
        rows = json.loads(Path('assets/data/entries_bayna_print34_20261206.json').read_text())['entries']
        self.assertGreaterEqual(len(rows), 8)
        for i, word, n in [(6, 'أَنْكَرَ', 3), (7, 'أَنْمَاطٌ', 0), (8, 'أَنْمُلَةٌ', 1)]:
            with self.subTest(word=word):
                a = rows[i-1]
                self.assertEqual((a['id'], a['arabic']), (f'bayna_print34_20261206_{i:03}', word))
                self.assertEqual((a['source_provenance']['printed_page'], a['source_provenance']['pdf_page']), (34, 38))
                self.assertEqual(a['example_evidence'].count('printed_source_example'), n)
                self.assertTrue(all(unicodedata.normalize('NFC', s) == s for s in a['examples_ar']))
        self.assertEqual(rows[6]['source_provenance']['cross_reference'], 'نَمَطٌ')
        self.assertEqual(rows[7]['examples_ar'][0], '﴿وَإِذَا خَلَوْا عَضُّوا عَلَيْكُمُ الْأَنَامِلَ مِنَ الْغَيْظِ﴾')

    def test_left_cross_references_and_mixed_verb_in_print(self):
        rows = json.loads(Path('assets/data/entries_bayna_print34_20261206.json').read_text())['entries']
        expected = [(9,'أَنْهَارٌ','نَهْرٌ'),(10,'أَنْهَى',None),(11,'أَنْوَارٌ','نُورٌ'),(12,'أَنْوَاعٌ','نَوْعٌ'),(13,'أُنُوفٌ','أَنْفٌ')]
        for i,word,xref in expected:
            with self.subTest(word=word):
                e = rows[i-1]
                self.assertEqual((e['id'],e['arabic']), (f'bayna_print34_20261206_{i:03}',word))
                self.assertEqual(e['source_provenance'].get('cross_reference'),xref)
                self.assertEqual(e['example_evidence'].count('printed_source_example'),int(i==10))
                if i==10:
                    self.assertEqual(e['visual_verification']['status'],'printed_meaning_grouping_discrepancy')
                    self.assertFalse(any('يَنْهَى' in text for text in e['examples_ar']))

    def test_left_elegance_and_two_hollow_verbs(self):
        rows = json.loads(Path('assets/data/entries_bayna_print34_20261206.json').read_text())['entries']
        expected = [(14,'أَنِيقٌ',1),(15,'أَهَابَ',1),(16,'أَهَاجَ',2)]
        for i,word,n in expected:
            with self.subTest(word=word):
                e = rows[i-1]
                self.assertEqual((e['id'],e['arabic']), (f'bayna_print34_20261206_{i:03}',word))
                self.assertEqual(e['example_evidence'].count('printed_source_example'),n)
                self.assertEqual((e['source_provenance']['printed_page'],e['source_provenance']['pdf_page']),(34,38))
        self.assertIn('إِهَابَةٌ',' '.join(rows[14]['grammar']))
        self.assertIn('إِهَاجَةٌ',' '.join(rows[15]['grammar']))
        self.assertIn('الشِّعْرُ',rows[15]['examples_ar'][1])

    def test_left_diptotes_and_humiliation(self):
        rows = json.loads(Path('assets/data/entries_bayna_print34_20261206.json').read_text())['entries']
        expected = [(17,'أَهَازِيجُ'),(18,'أَهَانَ'),(19,'أَهْبَلُ')]
        for i,word in expected:
            with self.subTest(word=word):
                e = rows[i-1]
                self.assertEqual((e['id'],e['arabic']), (f'bayna_print34_20261206_{i:03}',word))
                self.assertEqual(e['example_evidence'].count('printed_source_example'),1)
        self.assertIn('بِأَهَازِيجَ شَعْبِيَّةٍ',rows[16]['examples_ar'][1])
        self.assertIn('هُبْلٌ',' '.join(rows[18]['grammar']))

    def test_left_final_four_with_original_masdar_ids(self):
        manifest = json.loads(Path('assets/data/corpus_manifest.json').read_text())['files']
        rows = [e for p in manifest for e in json.loads(Path(p).read_text())['entries']]
        targets = [
            ('أَهْتَمُ',['bayna_print34_20261206_020'],None,1),
            ('أَهْدَابٌ',['bayna_print34_20261206_021'],'هَدَبٌ / هُدْبٌ',0),
            ('إِهْدَارٌ',['l4draft04_016','l4u11_022','lexical_enrichment_017'],'أَهْدَرَ',0),
            ('أَهْدَافٌ',['bayna_print34_20261206_022'],'هَدَفٌ',0),
        ]
        for word,ids,xref,n in targets:
            with self.subTest(word=word):
                match = [e for e in rows if e['arabic']==word]
                self.assertEqual([e['id'] for e in match],ids)
                e = match[0]
                self.assertEqual(e['source_provenance'].get('cross_reference'),xref)
                self.assertEqual((e['source_provenance']['printed_page'],e['source_provenance']['pdf_page']),(34,38))
                self.assertEqual(e['example_evidence'].count('printed_source_example'),n)
