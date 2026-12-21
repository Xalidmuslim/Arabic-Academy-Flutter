import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"assets/data"

class RecheckPageTwentySevenPartTwo(unittest.TestCase):
    def test_scoped_wording_preserves_ids_and_marks_printed_examples(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        level=index('entries_level2_15_16','id')
        social=index('entries_verbs_social_20261025','id')
        lesson=index('entries','id')
        overlay=index('reviewed_articles_v1','arabic')
        ledger=(ROOT/'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        for row, word, count in (
            (lesson['l1u5_025'],'أَكَلَ',4),
            (social['editorial_verbs_social_20261025_097'],'أَكْمَلَ',3),
            (level['l2u16_014'],'آلَةٌ',3),
        ):
            with self.subTest(word=word):
                self.assertEqual(row['arabic'],word)
                reviewed=overlay[word]
                self.assertEqual(reviewed['source_pdf_page'],31)
                self.assertGreaterEqual(len(row['grammar']),2)
                expected_examples=[x['ar'] for x in reviewed['examples']]
                if row['id']=='l1u5_025':
                    expected_examples.append('آكُلُ ثَلَاثَ وَجَبَاتٍ.')
                    self.assertEqual(row['example_evidence'][-1], 'printed_textbook_example')
                self.assertEqual(row['examples_ar'],expected_examples)
                self.assertEqual([i for i,x in enumerate(reviewed['examples']) if x.get('provenance')=='printed_source_example'],list(range(count)))
                self.assertRegex(ledger,r'أُكْسِجِينٌ\t[^\n]*\t27/31\tno\tchecked_2026-12-06')
