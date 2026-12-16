import json
import unicodedata
import unittest
from pathlib import Path
from validate_dictionary import load_corpus

D=Path(__file__).resolve().parents[1]/'assets'/'data'

def read(name): return json.loads((D/name).read_text())
def n(s): return unicodedata.normalize("NFC",s)
def by_id(f,key): return next(x for x in read(f)['entries'] if x['id']==key)

class PrintedPage325RightTail(unittest.TestCase):
    def test_plural_cross_references(self):
        f='entries_bayna_print325_right_tail_20261217.json'
        self.assertIn('assets/data/'+f, read('corpus_manifest.json')['files'])
        rows=read(f)['entries']
        self.assertEqual([(x['arabic'],x['source_provenance']['cross_reference']) for x in rows],
                         [('مَعَابِدُ','مَعْبَدٌ'),('مَعَارِفُ','مَعْرِفَةٌ'),('مَعَارِكُ','مَعْرَكَةٌ')])
        self.assertTrue(all(x['example_evidence']==['editorial_example_i3rab_reviewed'] for x in rows))

    def test_existing_forms_and_references(self):
        entries={n(x['arabic']):x['id'] for x in load_corpus()['entries']}
        self.assertEqual(entries[n('مُعَادٍ')], 'bayna_textbook_v2u11_056')
        self.assertEqual(entries[n('مُعَادٌ')], 'ind_adjective_context_20261025_126')
        x=by_id('entries_bayna_textbook_v1u6_20261209.json','bayna_textbook_v1u6_033')
        self.assertEqual(x['source_provenance']['quran_reference'],'2:43')
        self.assertEqual(x['examples_ar'][3],n('وَارْكَعُوا مَعَ الرَّاكِعِينَ'))
        x=by_id('entries_nouns_community_20261025.json','ind_noun_community_20261026_186')
        self.assertEqual(x['source_provenance']['example_continuation_column'],'left')
        self.assertEqual(x['examples_ar'][0],'كَيْفَ تَحْصُلُ عَلَى مَعَاشِكَ؟')
        self.assertEqual(x['examples_ar'][2],n('وَجَعَلْنَا النَّهَارَ مَعَاشًا'))
        self.assertTrue(any(n('تَّقَاعُدِ') in n(m) for m in [x['meaning_ar'],*x['additional_meanings_ar']]))
