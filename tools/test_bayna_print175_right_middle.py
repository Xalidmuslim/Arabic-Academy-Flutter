import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint175RightMiddleTest(unittest.TestCase):
    def test_p175_right_middle(self):
        def rows(path):
            return json.loads((D / path).read_text())['entries']
        drag = next(x for x in rows('entries_verbs_home_20261025.json')
                    if x['id'] == 'editorial_verbs_home_20261025_063')
        self.assertIn('دَفَعَ', drag['antonyms'][0])
        name = 'entries_bayna_print175_right_middle_20261214.json'
        self.assertIn(name, (D / 'corpus_manifest.json').read_text())
        for row, q, excerpt in zip([drag, *rows(name)], ['54:48', '5:42', '7:116'],
                ['يَوْمَ يُسْحَبُونَ فِي النَّارِ عَلَى وُجُوهِهِمْ',
                 'سَمَّاعُونَ لِلْكَذِبِ أَكَّالُونَ لِلسُّحْتِ',
                 'فَلَمَّا أَلْقَوْا سَحَرُوا أَعْيُنَ النَّاسِ']):
            self.assertEqual(row['source_provenance']['printed_page'], 175)
            self.assertEqual(row['source_provenance']['quran_reference'], q)
            self.assertEqual(row['examples_ar'][1], normalize('NFC', excerpt))
            self.assertEqual(row['example_evidence'][1], 'printed_quran_excerpt')
