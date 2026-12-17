import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print354LeftMiddle(unittest.TestCase):
    def test_intransitive_preserves_the_prior_id_and_books(self):
        a=next(e for e in rows('entries_verbs_nature_20261025.json') if e['id']=='editorial_verbs_nature_20261025_011')
        self.assertIn(n('نَزَلَ الْمَطَرُ عِنْدَ الْفَجْرِ.'),a['examples_ar'])
        self.assertEqual(a['examples_ar'][3],n('وَبِالْحَقِّ أَنْزَلْنَاهُ وَبِالْحَقِّ نَزَلَ'))
        self.assertEqual(a['example_evidence'][3],'printed_quran_excerpt')
        self.assertTrue(a['book_references'])
    def test_distinct_causative_and_quote_boundaries(self):
        b,=rows('entries_bayna_print354_left_mid_20261217.json')
        self.assertEqual(b['arabic'],n('نَزَّلَ'))
        self.assertEqual(b['source_provenance']['quran_references'],['16:101','2:176'])
        self.assertEqual(b['example_evidence'][2:4],['printed_quran_full_verse','printed_quran_excerpt'])
        self.assertTrue(b['examples_ar'][2].endswith(n('بَلْ أَكْثَرُهُمْ لَا يَعْلَمُونَ')))
        self.assertEqual(b['examples_ar'][3],n('ذَلِكَ بِأَنَّ اللَّهَ نَزَّلَ الْكِتَابَ بِالْحَقِّ'))
