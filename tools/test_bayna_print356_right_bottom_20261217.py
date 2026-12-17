import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def row(f,k):return next(e for e in json.loads((D/f).read_text())['entries'] if e['id']==k)
def n(s): return u.normalize('NFC',s)
class Print356RightBottom(unittest.TestCase):
    def test_four_print_senses_and_aliases_preserve_existing_ids(self):
        for f,k in [('entries_level3_05_06.json','l3u05_031'),('entries_verbs_learning_20261025.json','editorial_verbs_learning_20261025_058'),('entries_practical_crafts_20261025.json','editorial_crafts_20261025_068')]:
            e=row(f,k)
            self.assertEqual(e['arabic'],n('نَشَرَ'))
            self.assertEqual(e['source_provenance']['print_segment'],'bottom')
            self.assertEqual(e['example_evidence'][:6],['printed_source_example']*6)
            self.assertEqual(e['examples_ar'][5],n('نُشِرَ هَذَا الْمُعْجَمُ عَامَ ١٤٢٥هـ.'))
            self.assertIn(n('بِالْمِنْشَارِ'),e['examples_ar'][1])
            self.assertIn(n('أَذَاعَ: فِي سِيَاقِ الْخَبَرِ.'),e['synonyms'])
            if k=='l3u05_031': self.assertEqual(len(e['book_references']),2)
