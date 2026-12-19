import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path("assets/data")
N=lambda s:normalize("NFC",s)
B='entries_bayna_textbook_'
FILES=('entries.json', B+'v1u3_20261209.json', B+'v1u1_20261208.json')
IDS=('demo5','l1u3_052','l1u3_008','l1u3_001','bayna_textbook_v1u3_020','bayna_textbook_v1u1_016','l1u3_051')

class HousingCards16To22(unittest.TestCase):
    def test_examples_and_scope(self):
        rows={r['id']:r for f in FILES for r in json.loads((ROOT/f).read_text())['entries']}
        for i,k in enumerate(IDS,16):
            with self.subTest(position=i):
                r=rows[k]
                ref=next(x for x in r['book_references'] if (x['book'],x['chapter'])==(1,3))
                self.assertEqual((ref['printed_glossary_position'],ref['pdf_glossary_page']),(i,257))
                self.assertEqual(len(r['examples_ar']),len(r['example_evidence']))
                self.assertTrue(all(N(x)==x for x in r['examples_ar']))
                self.assertTrue(r['usage_note_ar'])
                self.assertGreaterEqual(len(r['grammar']),2)
                if i not in (17,22):
                    self.assertIn('textbook_source_example',r['example_evidence'])
        self.assertIn(N('قَبِيحَةٌ'), ' '.join(rows[IDS[2]]['antonyms']))
        self.assertIn(N('أَسْكُنُ فِي حَيِّ الْمَطَارِ.'),rows[IDS[3]]['examples_ar'])
        self.assertTrue(any(x.endswith('sura62-aya9.html') for x in rows[IDS[1]]['sources']))
        self.assertFalse(any(x.endswith('sura62-aya24.html') for x in rows[IDS[1]]['sources']))
        five=rows[IDS[5]]
        self.assertEqual(five['arabic'], N('خَمْسَةٌ'))
        self.assertIn(N('فِي الشَّقَّةِ خَمْسُ غُرَفٍ.'),five['examples_ar'])
        self.assertEqual(rows[IDS[6]]['synonyms'],[])
