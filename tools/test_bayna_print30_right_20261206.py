"""Fresh work starts after the retrospective queue without modifying old IDs."""
import json
import re
import unicodedata as ud
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NAME='assets/data/entries_bayna_print30_20261206.json'
WORDS=['إِمْتَاعٌ','أَمْتَعَ','أَمْثَالٌ','أَمْثِلَةٌ','أَمَدَّ','إِمْدَادٌ','أَمَرَ','أُمَرَاءُ','أَمْرَاضٌ','أَمْسَى','إِمْضَاءٌ','أَمْضَى','أَمْطَارٌ','أَمْعَنَ','إِمْكَانٌ','إِمْكَانِيَّةٌ','أَمْكَنَ']

class PrintThirtyNewWork(unittest.TestCase):
    def test_exact_new_records_loaded_once(self):
        manifest=json.loads((ROOT/'assets/data/corpus_manifest.json').read_text())['files']
        self.assertEqual(manifest.count(NAME),1)
        rows=json.loads((ROOT/NAME).read_text())['entries']
        self.assertEqual([x['arabic'] for x in rows],WORDS)
        self.assertEqual(len({x['id'] for x in rows}),17)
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
            self.assertEqual(sum(r=='printed_source_example' for r in e['example_evidence']),3 if i == 16 else 1 if i in (13,15) else 2 if i in (1,4,6,9,11) else 0)
            for s in [e['arabic'],e['meaning_ar'],e['usage_note_ar'],*e['grammar'],*e['examples_ar']]:
                self.assertEqual(s,ud.normalize('NFC',s))
                self.assertNotRegex(s,r'[\u0400-\u04ff]')
                self.assertRegex(s,r'[\u064b-\u065f]')

    def test_noun_and_verb_keep_distinct_ids_and_evidence(self):
        manifest=json.loads((ROOT/'assets/data/corpus_manifest.json').read_text())['files']
        rows=[e for f in manifest for e in json.loads((ROOT/f).read_text())['entries']]
        noun=[e for e in rows if e['arabic']=='أَمْرٌ']
        verb=[e for e in rows if e['arabic']=='أَمَرَ']
        self.assertEqual([e['id'] for e in noun],['semantic_polysemy_20261025_018'])
        self.assertEqual([e['id'] for e in verb],['bayna_print30_20261206_007'])
        self.assertEqual(noun[0]['source_provenance']['printed_page'],30)
        self.assertEqual(verb[0]['source_provenance']['printed_page'],30)
        self.assertIn('أَوَامِرُ', ' '.join(noun[0]['grammar']))
        self.assertIn('أُمُورٌ', ' '.join(noun[0]['grammar']))
        self.assertIn('مُرْ', ' '.join(verb[0]['grammar']))

    def test_existing_right_column_ids_keep_their_roles(self):
        manifest=json.loads((ROOT/'assets/data/corpus_manifest.json').read_text())['files']
        rows=[e for f in manifest for e in json.loads((ROOT/f).read_text())['entries']]
        for word,id,scope in [
            ('أَمْسِ','l1u10_023','standalone_headword_gloss_and_attributed_examples'),
            ('إِمْسَاكٌ','ind_noun_health_20261025_047','standalone_headword_and_cross_reference'),
            ('أَمْسَكَ','editorial_verbs_home_20261025_080','standalone_headword_gloss_and_attributed_examples'),
        ]:
            with self.subTest(word=word):
                matches=[e for e in rows if e['arabic']==word]
                self.assertEqual([e['id'] for e in matches],[id])
                e=matches[0]
                self.assertEqual(e['source_provenance']['evidence_scope'],scope)
                self.assertEqual((e['source_provenance']['printed_page'], e['source_provenance']['pdf_page']),(30,34))
                self.assertEqual(len(e['example_evidence']),len(e['examples_ar']))
                for s in [e['arabic'],e['meaning_ar'],e['usage_note_ar'],*e['grammar'],*e['examples_ar']]:
                    self.assertEqual(s,ud.normalize('NFC',s))
                    self.assertNotRegex(s,r'[\u0400-\u04ff]')
                if word=='إِمْسَاكٌ':
                    self.assertIn('الْبُرَازِ',e['meaning_ar'])
                    self.assertEqual(e['source_provenance']['cross_reference'],'أَمْسَكَ')
                    self.assertTrue(all(x=='editorial_example_i3rab_reviewed' for x in e['example_evidence']))

    def test_rain_preserves_both_legacy_ids_and_intestines_stays_unique(self):
        manifest=json.loads((ROOT/'assets/data/corpus_manifest.json').read_text())['files']
        rows=[e for f in manifest for e in json.loads((ROOT/f).read_text())['entries']]
        verbs=[e for e in rows if e['arabic']=='أَمْطَرَ']
        self.assertEqual([e['id'] for e in verbs],['l1u10_024','editorial_verbs_nature_20261025_047'])
        self.assertEqual(verbs[0]['source_provenance']['printed_page'],30)
        self.assertEqual(verbs[0]['meaning_ar'],verbs[1]['meaning_ar'])
        self.assertIn('أَمْطَرَتِ السَّمَاءُ طَوَالَ اللَّيْلِ.',verbs[0]['examples_ar'])
        nouns=[e for e in rows if e['arabic'] in {'أَمْعَاءٌ', 'أَمْعَاءُ'}]
        self.assertEqual([e['id'] for e in nouns],['ind_noun_health_20261025_075'])
        self.assertEqual(nouns[0]['arabic'],'أَمْعَاءٌ')
        self.assertEqual(nouns[0]['source_provenance']['printed_page'],30)
        self.assertIn('مِعًى',' '.join(nouns[0]['grammar']))
