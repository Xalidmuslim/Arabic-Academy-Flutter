import json
from pathlib import Path
import unittest
import unicodedata as u

D=Path('assets/data')
FILE='entries_bayna_print165_left_open_20261214.json'

def n(s):
    return u.normalize('NFC',s)

def read(file):
    return json.loads((D/file).read_text())['entries']

class BaynaPrint165LeftCloseTest(unittest.TestCase):
    def test_existing_ids_and_distinct_printed_forms(self):
        manifest=json.loads((D/'corpus_manifest.json').read_text())
        self.assertIn(f'assets/data/{FILE}',manifest['files'])
        b,c,d,e,f,g=read(FILE)
        self.assertEqual(tuple(x['arabic'] for x in (b,c,d,e,f,g)),
                         tuple(map(n,('زَحَرَ','زَحْزَحَ','زَحْفٌ','زَحْلَقَ','زَخَرَ','زُخْرُفٌ'))))
        self.assertEqual(b['source_provenance']['printed_present'],'يَزْحَرُ')
        self.assertEqual(d['source_provenance']['cross_reference'],'زَحَفَ')
        self.assertEqual(g['source_provenance']['printed_plurals'],['زَخَارِفُ'])
        a=next(x for x in read('entries.json') if x['id']=='l2u04_025')
        self.assertFalse(a['book_reference']['official_end_glossary_checked'])
        v=next(x for x in read('entries_verbs_nature_20261025.json')
               if x['id']=='editorial_verbs_nature_20261025_006')
        self.assertNotIn(n('بِبُطْءٍ'),v['meaning_ar'])
        self.assertIn(n('زَحَفَ الثُّعْبَانُ بِسُرْعَةٍ'),v['examples_ar'][0])
        self.assertIn(n('زَحَفَ الطِّفْلُ قَبْلَ أَنْ يَتَعَلَّمَ الْمَشْيَ.'),v['examples_ar'])
        self.assertEqual(g['example_evidence'][1:],['printed_quran_excerpt']*2)
        for x in (a,b,c,d,e,f,g,v):
            self.assertEqual(x['source_provenance']['printed_page'],165)
            self.assertEqual(x['source_provenance']['pdf_page'],169)
