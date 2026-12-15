import json
import unittest
import unicodedata
from pathlib import Path


class Print187RightTopTest(unittest.TestCase):
    def test_exact_printed_examples_and_existing_ids(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        def row(file, id):
            return next(e for e in json.loads((d/file).read_text())['entries'] if e['id'] == id)
        wide = row('entries_bayna_textbook_v4u16_20261212.json','bayna_textbook_v4u16_033')
        self.assertIn(n('يُزْرَعُ الْأُرُزُّ'), wide['examples_ar'][0])
        self.assertEqual(wide['book_references'][0]['printed_glossary_position'], 33)
        screen = row('entries_nouns_technology_20261025.json','ind_noun_technology_20261026_006')
        self.assertIn(n('الشَّاشِ الْقُطْنِيِّ'), screen['additional_meanings_ar'][0])
        shore = row('entries.json','l1u10_017')
        self.assertEqual(shore['source_provenance']['quran_reference'], '28:30')
        self.assertEqual(shore['examples_ar'][1], n('فَلَمَّا أَتَاهَا نُودِيَ مِنْ شَاطِئِ الْوَادِ الْأَيْمَنِ فِي الْبُقْعَةِ الْمُبَارَكَةِ'))
        self.assertEqual(shore['book_references'][0]['printed_glossary_position'], 24)
        self.assertEqual(row('entries_nouns_environment_20261025.json','ind_noun_environment_20261026_046')['arabic'], n('شَاطِئٌ'))
