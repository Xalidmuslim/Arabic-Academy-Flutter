import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def row(f,k):return next(e for e in json.loads((D/f).read_text())['entries'] if e['id']==k)
def n(s): return u.normalize('NFC',s)
class Print357RightTop(unittest.TestCase):
    def test_plural_cross_reference_and_setup_verb_keep_ids(self):
        a=row('entries_bayna_textbook_v2u13_20261210.json','bayna_textbook_v2u13_045')
        b=row('entries_bayna_textbook_v2u02_20261209.json','bayna_textbook_v2u02_056')
        self.assertEqual(a['source_provenance']['cross_reference'],n('نَصْرَانِيٌّ'))
        self.assertEqual(a['example_evidence'],['editorial_example_i3rab_reviewed'])
        self.assertEqual(b['examples_ar'][0],n('نَصَبَ خَيْمَةً فِي الصَّحْرَاءِ.'))
        self.assertIn(n('عَلَامَةُ النَّصْبِ'),b['usage_note_ar'])
        self.assertTrue(a['book_references'] and b['book_references'])
    def test_advice_aliases_retain_full_verse_and_course_ids(self):
        for f,k in [('entries.json','l1u15_032'),('entries_level3_15_16.json','l3u15_028'),('entries_verbs_learning_20261025.json','editorial_verbs_learning_20261025_032')]:
            e=row(f,k)
            self.assertEqual(e['source_provenance']['quran_reference'],'7:79')
            self.assertEqual(e['example_evidence'][0],'printed_quran_full_verse')
            self.assertIn(n('وَنَصَحْتُ لَكُمْ'),e['examples_ar'][0])
            self.assertTrue(e['examples_ar'][0].endswith(n('تُحِبُّونَ النَّاصِحِينَ')))
