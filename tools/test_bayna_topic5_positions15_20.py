import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]/'assets/data'
CASES=(
 ('entries_bayna_textbook_v1u4_20261209.json','bayna_textbook_v1u4_013',15,139,154,'illustrated_label'),
 ('entries.json','l2u03_002',16,137,173,'illustrated_label'),
 ('entries.json','l2u03_003',17,137,None,'illustrated_label'),
 ('entries_bayna_textbook_v1u5_20261209.json','bayna_textbook_v1u5_018',18,132,178,'digits_only'),
 ('entries.json','l1u5_011',19,137,184,'illustrated_label'),
 ('entries.json','l1u5_010',20,134,186,'dialogue_example'),
)

class Topic5Positions15To20(unittest.TestCase):
    def test_scoped_textbook_evidence_and_existing_ids(self):
        for file,key,pos,page,pdf,kind in CASES:
            with self.subTest(id=key):
                row,=(r for r in json.loads((ROOT/file).read_text())['entries'] if r['id']==key)
                ref,=(r for r in row['book_references'] if (r['book'],r.get('part'),r['chapter'],r.get('printed_glossary_position'))==(1,1,5,pos))
                self.assertEqual((ref['verified_textbook_lesson_page'],ref['verified_textbook_pdf_page']),(page-22,page))
                self.assertEqual(ref['verified_textbook_witness_type'],kind)
                self.assertEqual(row.get('source_provenance',{}).get('pdf_page'),pdf)
                self.assertEqual(len(row['examples_ar']),len(row['example_evidence']))
                for t in (row['meaning_ar'],row['usage_note_ar'],*row['grammar'],*row['examples_ar']):
                    self.assertEqual(t,normalize('NFC',t))
                    self.assertNotRegex(t,'[А-Яа-яЁё]')
                if pos==17:
                    self.assertIn('زَوْجٌ',str(row['synonyms']))
                    self.assertEqual(row['related_print_source']['pdf_page'],173)
                if pos==18:
                    self.assertEqual(ref['verified_numeric_witness'],'٦٠')
                    self.assertNotIn('printed_lesson_label',ref)
                if pos==20:
                    self.assertEqual(len(row['additional_meanings_ar']),1)
