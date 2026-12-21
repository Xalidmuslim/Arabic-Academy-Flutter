import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]/'assets/data'
U='entries_bayna_textbook_v1u5_20261209.json'
E='entries.json'
CASES=(
 (E,'l1u5_005',28,132,237,'عَشَاءٌ'),
 (U,'bayna_textbook_v1u5_029',29,134,None,'عَفْوًا'),
 (U,'bayna_textbook_v1u5_030',30,136,242,'عَلَى'),
 (E,'l1u5_015',31,134,243,'عِنَبٌ'),
 (E,'l1u5_004',32,132,249,'غَدَاءٌ'),
 (E,'l1u5_012',33,134,257,'فَاكِهَةٌ'),
 (E,'l1u5_030',34,134,263,'فَضَّلَ'),
 (E,'l1u5_003',35,132,263,'فُطُورٌ'),
)
N=lambda s:normalize('NFC',s)

class Topic5Positions28To35(unittest.TestCase):
    def test_textbook_evidence_and_existing_ids(self):
        corpora={f:json.loads((ROOT/f).read_text())['entries'] for f in (E,U)}
        for file,key,pos,page,pdf,word in CASES:
            with self.subTest(id=key):
                row,=(r for r in corpora[file] if r['id']==key)
                ref,=(r for r in row['book_references'] if (r['book'],r.get('part'),r['chapter'],r.get('printed_glossary_position'))==(1,1,5,pos))
                self.assertEqual(N(row['arabic']),N(word))
                self.assertEqual((ref['verified_textbook_lesson_page'],ref['verified_textbook_pdf_page']),(page-22,page))
                self.assertEqual(row.get('source_provenance',{}).get('pdf_page'),pdf)
                self.assertEqual(len(row['examples_ar']),len(row['example_evidence']))
                for t in (row['meaning_ar'],row['usage_note_ar'],*row['grammar'],*row['examples_ar']):
                    self.assertEqual(t,N(t))
                    self.assertNotRegex(t,'[А-Яа-яЁё]')
                if pos==29:
                    self.assertEqual(row['related_print_source']['pdf_page'],239)
                    self.assertFalse(row['related_print_source']['standalone_headword'])
                if pos==35:
                    self.assertEqual(N(row['source_provenance']['printed_headword']),N('فُطُورٌ'))
                    self.assertEqual(ref['printed_headword'],N('فَطُور'))
                    self.assertIn(N('الْفَطُورَ'),ref['verified_lesson_phrase'])
