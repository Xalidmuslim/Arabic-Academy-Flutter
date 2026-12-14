import json
from pathlib import Path
import unittest
import unicodedata as u

D=Path('assets/data')
def get(file,key):
    return next(x for x in json.loads((D/file).read_text())['entries'] if x['id']==key)
def n(s):
    return u.normalize('NFC',s)

class BaynaPrint166FarmTest(unittest.TestCase):
    def test_noun_verb_and_relational_form_have_separate_attribution(self):
        rows=[
          get('entries_level2_13_14.json','l2u13_015'),
          get('entries_editorial_agriculture_20261026.json','editorial_agriculture_20261026_001'),
          get('entries_adjectives_context_20261025.json','ind_adjective_context_20261025_093'),
          get('entries_bayna_textbook_v2u04_20261210.json','bayna_textbook_v2u04_025'),
          get('entries.json','l2u06_032'),
          get('entries_verbs_nature_20261025.json','editorial_verbs_nature_20261025_063'),
        ]
        for row in rows:
            self.assertEqual(row['source_provenance']['printed_page'],166)
            self.assertEqual(row['source_provenance']['pdf_page'],170)
        for row in rows[:4]:
            self.assertEqual(row['source_provenance']['cross_reference'],'زَرَعَ')
            self.assertNotIn('printed_source_example',row['example_evidence'])
        self.assertIn('سَيَمُوتُ',rows[3]['book_reference']['attribution_note'])
        self.assertEqual(rows[2]['book_references'][0]['printed_glossary_position'],20)
        for row in rows[4:]:
            self.assertEqual(row['source_provenance']['printed_present'],'يَزْرَعُ')
            self.assertEqual(row['example_evidence'][:2],['printed_quran_excerpt']*2)
            self.assertEqual(row['examples_ar'][0],n('قَالَ تَزْرَعُونَ سَبْعَ سِنِينَ دَأَبًا'))
            self.assertEqual(row['examples_ar'][1],n('ثُمَّ يُخْرِجُ بِهِ زَرْعًا مُخْتَلِفًا أَلْوَانُهُ'))
