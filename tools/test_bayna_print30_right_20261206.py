"""Fresh work starts after the retrospective queue without modifying old IDs."""
import json
import re
import unicodedata as ud
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NAME='assets/data/entries_bayna_print30_20261206.json'
WORDS=['إِمْتَاعٌ','أَمْتَعَ','أَمْثَالٌ','أَمْثِلَةٌ','أَمَدَّ','إِمْدَادٌ']

class PrintThirtyNewWork(unittest.TestCase):
    def test_exact_new_records_loaded_once(self):
        manifest=json.loads((ROOT/'assets/data/corpus_manifest.json').read_text())['files']
        self.assertEqual(manifest.count(NAME),1)
        rows=json.loads((ROOT/NAME).read_text())['entries']
        self.assertEqual([x['arabic'] for x in rows],WORDS)
        self.assertEqual(len({x['id'] for x in rows}),6)
        counts={w:0 for w in WORDS}
        for path in manifest:
            for e in json.loads((ROOT/path).read_text())['entries']:
                if (w:=ud.normalize('NFC',e['arabic'])) in counts: counts[w]+=1
        self.assertEqual(set(counts.values()),{1})
        for i,e in enumerate(rows):
            p=e['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page']),(30,34))
            self.assertEqual(len(e['examples_ar']),len(set(e['examples_ar'])))
            self.assertEqual(len(e['examples_ar']),len(e['example_evidence']))
            self.assertEqual(sum(r=='printed_source_example' for r in e['example_evidence']),2 if i in (1,4) else 0)
            for s in [e['arabic'],e['meaning_ar'],e['usage_note_ar'],*e['grammar'],*e['examples_ar']]:
                self.assertEqual(s,ud.normalize('NFC',s))
                self.assertNotRegex(s,r'[\u0400-\u04ff]')
                self.assertRegex(s,r'[\u064b-\u065f]')
