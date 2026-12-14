import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def n(s): return normalize('NFC',s)
def find(f,i):return next(x for x in json.loads((D/f).read_text())['entries'] if x['id']==i)
class BaynaPrint170RightOpenTest(unittest.TestCase):
    def test_future_prefix_and_question_meanings_with_stable_ids(self):
        name='entries_bayna_textbook_v1u4_20261209.json'
        self.assertIn('assets/data/'+name,json.loads((D/'corpus_manifest.json').read_text())['files'])
        a=find(name,'bayna_textbook_v1u4_014')
        self.assertEqual(a['book_reference']['printed_glossary_page'],235)
        self.assertIn(a['book_reference'],a['book_references'])
        self.assertEqual(a['arabic'],'سَـ')
        self.assertEqual(a['source_provenance']['printed_headword'],'س')
        self.assertEqual(a['source_provenance']['quran_reference'],'78:4–5')
        for f,i in [('l3u08_023','entries_level3_07_08.json'),('level1_topic1_025','entries.json'),('ind_noun_education_20261025_060','entries_nouns_education_20261025.json')]:
            b=find(i,f);self.assertEqual(b['source_provenance']['cross_reference'],n('سَأَلَ'))
            self.assertEqual(b['source_provenance']['printed_page'],170)
        for f,i in [('editorial_verbs_learning_20261025_022','entries_verbs_learning_20261025.json'),('level1_topic1_041','entries.json')]:
            c=find(i,f)
            self.assertEqual(c['source_provenance']['quran_reference'],'7:187; 79:42')
            self.assertEqual(c['examples_ar'][1],n('يَسْأَلُونَكَ عَنِ السَّاعَةِ'))
            self.assertEqual(c['examples_ar'][3],n('مَنْ سَأَلَ مِنْ غَيْرِ فَقْرٍ فَكَأَنَّمَا يَأْكُلُ الْجَمْرَ'))
            self.assertEqual(c['example_evidence'][3],'printed_hadith_excerpt')
