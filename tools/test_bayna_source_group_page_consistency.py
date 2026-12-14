import json
from pathlib import Path
import re
import unittest

class BaynaPrintedGroupProvenanceTest(unittest.TestCase):
    def test_editorial_group_does_not_contradict_verified_printed_page(self):
        checked=0
        for p in Path('assets/data').glob('entries_bayna_print*_20261214.json'):
            for e in json.loads(p.read_text())['entries']:
                value=e.get('source_provenance',{}).get('printed_page')
                group=re.fullmatch(r'original_printed_bayna_page(\d+)_.*_editorial',e.get('source_group',''))
                if group and value:
                    with self.subTest(id=e['id'],file=p.name):
                        self.assertEqual(int(group[1]),value)
                        self.assertEqual(e['visual_verification']['printed_page'],value)
                        self.assertEqual(e['source_provenance']['pdf_page'],value+4)
                    checked+=1
        self.assertGreaterEqual(checked,65)
