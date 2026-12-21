import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]/'assets/data'
CASES=(
 ('entries_bayna_print37_20261206.json','bayna_print37_20261206_015',3,139,41),
 ('entries_nouns_time_planning_20261026.json','editorial_time_20261026_004',4,139,100),
 ('entries.json','l1u5_014',5,135,94),
 ('entries_bayna_textbook_v1u4_20261209.json','bayna_textbook_v1u4_009',6,139,100),
 ('entries_bayna_textbook_v1u1_20261208.json','bayna_textbook_v1u1_013',7,132,101),
 ('entries_bayna_textbook_v1u5_20261209.json','bayna_textbook_v1u5_008',8,132,106),
)

class Topic5Positions3To8(unittest.TestCase):
    def test_scoped_textbook_evidence_and_existing_ids(self):
        for file,key,pos,page,pdf in CASES:
            with self.subTest(id=key):
                row,=(r for r in json.loads((ROOT/file).read_text())['entries'] if r['id']==key)
                ref,=(r for r in row['book_references'] if (r['book'],r['part'],r['chapter'],r.get('printed_glossary_position'))==(1,1,5,pos))
                self.assertEqual((ref['verified_textbook_lesson_page'],ref['verified_textbook_pdf_page']),(page-22,page))
                self.assertEqual(row['source_provenance']['pdf_page'],pdf)
                self.assertEqual(len(row['examples_ar']),len(row['example_evidence']))
                for t in (row['meaning_ar'],row['usage_note_ar'],*row['grammar'],*row['examples_ar']):
                    self.assertEqual(t,normalize('NFC',t))
                    self.assertNotRegex(t,'[А-Яа-яЁё]')
                if pos in (3,4,5,6):
                    self.assertEqual(ref['verified_textbook_witness_type'],'illustrated_label')
                else:
                    self.assertIn('printed_textbook_example',row['example_evidence'])
                if pos==4:
                    self.assertEqual(row['source_provenance']['printed_headword'],'ثَانٍ')
                    self.assertEqual(row['source_provenance']['evidence_scope'],'printed_feminine_ordinal_only_not_time_unit')
                if pos==8:
                    self.assertEqual(row['antonyms'],[])
