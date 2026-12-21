import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]/'assets/data'
U='entries_bayna_textbook_v1u5_20261209.json'
E='entries.json'
CASES=(
 (E,'l1u5_022',36,138,280,'قَلِيلٌ'),
 (E,'l1u5_017',37,134,281,'قَهْوَةٌ'),
 (E,'l1u5_021',38,138,286,'كَثِيرٌ'),
 (U,'bayna_textbook_v1u5_039',39,132,None,'كِيلٌ'),
 (E,'l1u5_037',40,136,294,'لَا'),
 (E,'l1u5_006',41,138,296,'لَحْمٌ'),
 (E,'l1u4_026',42,136,297,'لِمَاذَا'),
)
N=lambda s:normalize('NFC',s)

class Topic5Positions36To42(unittest.TestCase):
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
                if pos in (36,38):
                    self.assertIn(ref['verified_antonym'], row['antonyms'])
                if pos==39:
                    self.assertEqual(ref['verified_numeric_witnesses'],[N('٦٠ كِيلًا'),N('١٠٠ كِيلٍ')])
                if pos==40:
                    self.assertEqual(ref['verified_lesson_phrase'],N('لَا تَأْكُلْ ... لَا تَأْكُلْ. اِجْلِسْ.'))
                    self.assertNotIn('verified_antonym',ref)
