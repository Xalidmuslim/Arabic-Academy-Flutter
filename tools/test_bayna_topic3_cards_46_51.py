import json
from pathlib import Path
from unicodedata import normalize
import unittest

class HousingLastIndexCards(unittest.TestCase):
    def test_examples_are_distinct_from_phrase_rows_and_match_lesson(self):
        rows={r['id']:r for name in ('entries.json','entries_nouns_commerce_20261025.json',
              'entries_bayna_textbook_v1u3_20261209.json')
              for r in json.loads((Path('assets/data')/name).read_text())['entries']}
        expected=(('l1u3_021','أُرِيدُ سَخَّانًا وَمِرْآةً.'),
                  ('ind_noun_commerce_20261026_143','الْمُسْتَأْجِرُ: هَذِهِ شَقَّةٌ جَمِيلَةٌ.'),
                  ('bayna_textbook_v1u3_048','أُرِيدُ مُشَاهَدَةَ الشَّقَّةِ؟'),
                  ('l1u9_016','الْمُشْتَرِي: أُرِيدُ بَعْضَ الْأَثَاثِ.'),
                  ('l1u3_002','أَسْكُنُ فِي حَيِّ الْمَطَارِ.'),
                  ('demo_new2','وَمَاذَا تُرِيدُ لِلْمَطْبَخِ؟'))
        for i,(uid,example) in enumerate(expected,46):
            with self.subTest(id=uid):
                row=rows[uid]
                ref=next(r for r in row['book_references'] if (r['book'],r['chapter'])==(1,3))
                self.assertEqual(ref['printed_glossary_position'],i)
                evidence=dict(zip(row['examples_ar'],row.get('example_evidence',[])))
                self.assertEqual(evidence.get(normalize('NFC',example)),'textbook_source_example')
                self.assertGreaterEqual(len(row['grammar']),2)
        self.assertIn('bayna_textbook_v1u3_052',rows)
