import json
from pathlib import Path
import unittest
import unicodedata as u

D=Path('assets/data')
FILE='entries_bayna_print165_right_close_20261214.json'

class BaynaPrint165RightCloseTest(unittest.TestCase):
    def test_headwords_quotes_and_existing_hand_reference(self):
        self.assertIn(FILE,(D/'corpus_manifest.json').read_text())
        a,b,c=json.loads((D/FILE).read_text())['entries']
        self.assertEqual((a['arabic'],b['arabic'],c['arabic']),tuple(u.normalize('NFC', s) for s in ('زَجَّ','زُجَاجٌ','زَجَرَ')))
        self.assertIn('جُنُودِهِ',a['examples_ar'][0])
        self.assertTrue(b['examples_ar'][1].endswith(u.normalize('NFC','كَوْكَبٌ دُرِّيٌّ')))
        self.assertEqual(c['source_provenance']['continuation_column'],'left')
        self.assertEqual(c['examples_ar'][1],u.normalize('NFC','فَالزَّاجِرَاتِ زَجْرًا'))
        d=json.loads((D/'entries_bayna_textbook_v3u16_20261208.json').read_text())
        w=next(x for x in d['entries'] if x['id']=='bayna_textbook_v3u16_033')
        self.assertEqual(w['book_reference']['printed_glossary_position'],33)
        self.assertIn(u.normalize('NFC','هَذِهِ كَأْسٌ زُجَاجِيَّةٌ.'),w['examples_ar'])
        for row in (a,b,c,w):
            self.assertEqual(row['source_provenance']['pdf_page'],169)
            self.assertEqual(u.normalize('NFC',row['usage_note_ar']),row['usage_note_ar'])
