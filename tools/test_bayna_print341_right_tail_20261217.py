import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print341RightTail(unittest.TestCase):
    def test_origin_and_establishment_are_separate(self):
        r=rows('entries_bayna_print341_right_tail_20261217.json')
        self.assertEqual([x['arabic'] for x in r],['مَنْشَأٌ','مُنْشَأَةٌ'])
        self.assertEqual(r[0]['examples_ar'][1],n('أَيْنَ كَانَ مَنْشَؤُكَ؟'))
        self.assertIn('مُنْشَآتٌ',r[1]['grammar'][0])
    def test_publication_crosses_columns_but_keeps_id_and_prior_senses(self):
        e=next(x for x in rows('entries_adjectives_context_20261025.json') if x['id']=='ind_adjective_context_20261025_172')
        p=e['source_provenance']
        self.assertEqual((p['printed_page'],p['print_column'],p['continuation_print_column']),(341,'right','left'))
        self.assertEqual(e['examples_ar'][1],n('هَذَا الْكِتَابُ مِنْ مَنْشُورَاتِ الْمَكْتَبَةِ الْحَدِيثَةِ.'))
        self.assertIn(n('هَذَا ثَوْبٌ مَنْشُورٌ عَلَى الْحَبْلِ.'),e['examples_ar'])
    def test_previous_saw_and_towel_ids(self):
        for f,i in [('entries_editorial_architecture_20261026.json','editorial_architecture_20261026_098'),('entries_practical_crafts_20261025.json','editorial_crafts_20261025_006'),('entries_practical_home_20261025.json','editorial_home_20261025_005')]:
            e=next(x for x in rows(f) if x['id']==i)
            self.assertEqual(e['source_provenance']['print_segment'],'tail')
            self.assertEqual(e['source_provenance']['pdf_page'],344)
