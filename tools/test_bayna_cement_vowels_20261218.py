import json
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'
def n(s): return normalize('NFC',s)
def row(file,key,value):
    return next(e for e in json.loads((DATA / (file + '.json')).read_text())['entries'] if e.get(key)==value)

class CementVowels(unittest.TestCase):
    def test_attested_forms_do_not_become_duplicate_cards(self):
        key=n('إِسْمَنْتٌ')
        overlay=row('reviewed_articles_v1','arabic',key)
        self.assertEqual(n('إِسْمِنْت'), overlay['visual_verification']['printed_headword'])
        self.assertIn('page=96',' '.join(overlay['source_urls']))
        for path,i in [('entries_bayna_scan_verified_20261112','bayna_scan_v1_287'),
                       ('entries_editorial_architecture_20261026','editorial_architecture_20261026_072'),
                       ('entries_practical_crafts_20261025','editorial_crafts_20261025_018')]:
            with self.subTest(i=i):
                r=row(path,'id',i)
                self.assertEqual(r['arabic'],key)
                for variant in ('أَسْمَنْتٌ','إِسْمِنْتٌ'):
                    self.assertIn(n(variant),r['usage_note_ar'])
                self.assertEqual(r['book_references'],[])
                if i!='bayna_scan_v1_287':
                    self.assertNotIn('source_provenance',r)
                    self.assertIn('page=96', ' '.join(r['editorial_vocalization_sources']))
        self.assertEqual(overlay['synonyms'],[])
        self.assertEqual(overlay['contrasts'],[])
        rows=(ROOT/'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text().splitlines()
        a=next(s.split('\t') for s in rows if s.startswith(key+'\t'))
        self.assertEqual(a[2:],['14/18','yes','checked_2026-12-18'])
