import json
from pathlib import Path
from unicodedata import normalize
import unittest

N=lambda text:normalize('NFC',text)
class HousingCards38To45(unittest.TestCase):
    def test_examples_follow_index_function_and_lesson(self):
        rows={r['id']:r for name in ('entries.json','entries_nouns_commerce_20261025.json')
              for r in json.loads((Path('assets/data')/name).read_text())['entries']}
        expected=(('l1u3_018',38,'أُرِيدُ فُرْنًا وَثَلَّاجَةً.'),
                  ('l1u3_043',40,'كَمْ غُرْفَةً فِي الشَّقَّةِ؟'),
                  ('l1u5_037',41,'لَا، أَسْكُنُ فِي شَقَّةٍ.'),
                  ('l1u3_045',42,'لَدَيْنَا شَقَّةٌ جَمِيلَةٌ.'),
                  ('ind_noun_commerce_20261026_144',43,'الْمُؤَجِّرُ: لَدَيْنَا شَقَّةٌ جَمِيلَةٌ.'),
                  ('l1u4_029',45,'مَاذَا تُرِيدُ لِغُرْفَةِ النَّوْمِ؟'))
        for uid,no,example in expected:
            with self.subTest(id=uid):
                row=rows[uid]
                ref=next(r for r in row['book_references'] if (r['book'],r['chapter'])==(1,3))
                self.assertEqual(ref['printed_glossary_position'],no)
                evidence=dict(zip(row['examples_ar'],row.get('example_evidence',[]),strict=True))
                self.assertEqual(evidence.get(N(example)),'textbook_source_example')
                self.assertTrue(all(N(x)==x for x in evidence))
        row=rows['l1u4_030']
        ref=next(r for r in row['book_references'] if (r['book'],r['chapter'])==(1,3))
        self.assertEqual(ref['context_status'],'printed_grammar_label_only')
        self.assertNotIn('pdf_lesson_page',ref)
        self.assertIn(N('لَا تَجْزِمُ'),' '.join(row['grammar']))
        self.assertNotIn('textbook_source_example',row.get('example_evidence',[]))
