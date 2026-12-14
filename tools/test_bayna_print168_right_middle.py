import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def n(s): return normalize('NFC',s)
class BaynaPrint168RightMiddleTest(unittest.TestCase):
    def test_remembrance_fragment_and_three_flower_senses(self):
        name='entries_bayna_print168_right_middle_20261214.json'
        self.assertIn('assets/data/'+name,json.loads((D/'corpus_manifest.json').read_text())['files'])
        a,b=json.loads((D/name).read_text())['entries']
        self.assertEqual([a['arabic'],b['arabic']],list(map(n,['زَهِدَ','زَهْرٌ'])))
        self.assertEqual(a['examples_ar'][1],n('وَكَانُوا فِيهِ مِنَ الزَّاهِدِينَ'))
        self.assertEqual(a['source_provenance']['quran_reference'],'12:20')
        self.assertEqual(b['source_provenance']['cross_reference'],n('زَهْرَةٌ'))
        c=next(x for x in json.loads((D/'entries_nouns_environment_20261025.json').read_text())['entries'] if x['id']=='ind_noun_environment_20261026_104')
        self.assertEqual(c['source_provenance']['printed_plurals'],list(map(n,['زَهْرٌ','أَزْهَارٌ'])))
        self.assertTrue(c['examples_ar'][2].endswith(n('زَهْرَةَ الْحَيَاةِ الدُّنْيَا')))
        self.assertEqual(c['example_evidence'][2],'printed_quran_excerpt')
        self.assertTrue(any(n('نَضَارَتُهُ') in x for x in c['additional_meanings_ar']))
        for row in (a,b,c):
            v=row['source_provenance'];self.assertEqual((v['printed_page'],v['pdf_page'],v['print_column']),(168,172,'right'))
