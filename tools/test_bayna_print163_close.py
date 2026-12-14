import json
from pathlib import Path
import unittest

D=Path('assets/data')

class BaynaPrint163CloseTest(unittest.TestCase):
    def test_existing_entries_gain_dictionary_evidence_without_losing_textbook_links(self):
        for topic, i, segment, num in (
            ('v2u04_20261210','bayna_textbook_v2u04_022','right_to_left',1),
            ('v3u16_20261208','bayna_textbook_v3u16_032','left',2),
        ):
            d=json.loads((D/f'entries_bayna_textbook_{topic}.json').read_text())['entries']
            e=next(x for x in d if x['id']==i)
            self.assertEqual(e['source_provenance']['print_column'],segment)
            self.assertEqual(e['source_provenance']['printed_page'],163)
            self.assertEqual(e['source_provenance']['pdf_page'],167)
            self.assertEqual(e['example_evidence'].count('printed_source_example'),num)
            self.assertTrue(e['book_references'])
