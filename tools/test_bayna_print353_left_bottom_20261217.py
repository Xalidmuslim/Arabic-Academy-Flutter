import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print353LeftBottom(unittest.TestCase):
    def test_decaying_is_not_wood_boring(self):
        a,b=rows('entries_bayna_print353_left_bottom_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b)],list(map(n,['نَخِرَ','نَخَسَ'])))
        self.assertEqual(a['source_provenance']['additional_printed_example_lemma'],n('نَخَرَ'))
        self.assertEqual(a['example_evidence'][2],'printed_quran_full_verse_adjectival_parallel')
    def test_plant_sense_without_duplicate_or_source_misattribution(self):
        a=next(x for x in rows('entries_editorial_culinary_20261026.json') if x['id']=='editorial_culinary_20261026_035')
        self.assertIn(n('غِرْبَالٍ'),a['meaning_ar'])
        self.assertIn(n('شَجَرُ التَّمْرِ، وَالْوَاحِدَةُ نَخْلَةٌ.'),a['additional_meanings_ar'])
        self.assertEqual(a['source_provenance']['evidence_scope'],'standalone_headword_and_cross_reference_botanical_sense_only')
        b=next(x for x in rows('entries_bayna_textbook_v4u11_20261211.json') if x['id']=='bayna_textbook_v4u11_044')
        self.assertEqual(b['example_evidence'][1:3],['printed_quran_excerpt','printed_quran_full_verse'])
