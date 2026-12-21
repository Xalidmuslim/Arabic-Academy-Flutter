import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]/'assets/data'
CASES=(
 ('entries.json','l1u3_041',9,137,109,'يَجْلِسُ'),
 ('entries_bayna_textbook_v1u5_20261209.json','bayna_textbook_v1u5_010',10,137,None,'جَوْعَان'),
 ('entries.json','l1u5_018',11,135,127,'حَلِيب'),
 ('entries_bayna_textbook_v1u3_20261209.json','bayna_textbook_v1u3_020',12,139,133,'الْخَامِسَة'),
 ('entries.json','l1u5_009',13,133,134,'خُبْز'),
 ('entries.json','l1u5_007',14,137,143,'دَجَاج'),
)

class Topic5Positions9To14(unittest.TestCase):
    def test_scoped_textbook_evidence_and_existing_ids(self):
        for file,key,pos,page,pdf,label in CASES:
            with self.subTest(id=key):
                row,=(r for r in json.loads((ROOT/file).read_text())['entries'] if r['id']==key)
                ref,=(r for r in row['book_references'] if (r['book'],r.get('part'),r['chapter'],r.get('printed_glossary_position'))==(1,1,5,pos))
                self.assertEqual((ref['verified_textbook_lesson_page'],ref['verified_textbook_pdf_page']),(page-22,page))
                self.assertEqual(ref['printed_lesson_label'],normalize('NFC',label))
                self.assertEqual(row.get('source_provenance',{}).get('pdf_page'),pdf)
                self.assertEqual(len(row['examples_ar']),len(row['example_evidence']))
                if pos==10:
                    self.assertIn('جَائِعٌ',row['synonyms'])
                    self.assertIn('شَبْعَانُ',row['antonyms'])
                if pos==14:
                    self.assertEqual(row['antonyms'],[])
