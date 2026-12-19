import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path("assets/data")
N=lambda s:normalize("NFC",s)
IDS=('l1u3_013','l1u3_029','l1u3_005','bayna_textbook_v1u3_033','l1u3_022','l1u2_027')

class HousingCards30To35(unittest.TestCase):
    def test_examples_are_sourced_and_keep_lesson_context(self):
        rows={r['id']:r for f in ('entries.json','entries_bayna_textbook_v1u3_20261209.json') for r in json.loads((ROOT/f).read_text())['entries']}
        for i,k in enumerate(IDS,30):
            with self.subTest(position=i):
                r=rows[k]
                ref=next(x for x in r['book_references'] if (x['book'],x['chapter'])==(1,3))
                self.assertEqual((ref['printed_glossary_position'],ref['pdf_glossary_page']),(i,257))
                self.assertEqual(len(r['examples_ar']),len(r['example_evidence']))
                self.assertTrue(all(N(x)==x for x in r['examples_ar']))
                self.assertGreaterEqual(len(r['grammar']),2)
                self.assertIn('textbook_source_example',r['example_evidence'])
        self.assertIn(N('أَسِرَّةٌ'),' '.join(rows[IDS[0]]['grammar']))
        self.assertIn(N('سَكَنًا'),' '.join(rows[IDS[1]]['grammar']))
        self.assertIn(N('مَفْعُولٌ مُطْلَقٌ'),' '.join(rows[IDS[3]]['grammar']))
        self.assertIn(N('مَمْنُوعَةٌ مِنَ الصَّرْفِ'),' '.join(rows[IDS[4]]['grammar']))
        self.assertIn(N('كَمْ غُرْفَةً فِي الشَّقَّةِ؟'),rows[IDS[5]]['examples_ar'])
