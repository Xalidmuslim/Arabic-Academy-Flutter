import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Level two health index keeps verified senses and all previous IDs',
    () {
      final manifest =
          jsonDecode(
                File('assets/data/corpus_manifest.json').readAsStringSync(),
              )
              as Map<String, dynamic>;
      final words = decodeAndMergeCorpora(
        (manifest['files'] as List)
            .cast<String>()
            .map((path) => File(path).readAsStringSync())
            .toList(),
      );
      final unit = filterWordsByChapter(words, 2, 1);
      bool isIndex(Map<String, dynamic> ref) =>
          ref['book'] == 2 &&
          ref['chapter'] == 1 &&
          ref['part'] == 1 &&
          ref['source_type'] == 'print_textbook_index_position';
      final refs = unit.expand((word) => word.bookReferences).where(isIndex);
      expect(
        refs.map((ref) => ref['printed_glossary_position']),
        unorderedEquals(List.generate(69, (i) => i + 1)),
      );
      for (final (id, pos, ix, pdf) in const [
        ('l3u04_033', 1, 44, 39),
        ('bayna_scan_v1_090', 2, 45, 39),
        ('l2u03_037', 3, 46, 35),
        ('bayna_scan_v1_119', 4, 47, 35),
        ('bayna_scan_v1_159', 5, 48, 31),
        ('bayna_scan_v1_285', 6, 49, 44),
        ('l2u01_038', 7, 38, 30),
        ('bayna_scan_v1_339', 8, 50, 31),
        ('bayna_scan_v1_344', 9, 51, 43),
        ('bayna_scan_v1_393', 10, 52, 31),
        ('editorial_verbs_social_20261025_055', 11, 53, 39),
        ('bayna_textbook_v2u01_012', 12, 54, 30),
        ('semantic_polysemy_20261025_018', 13, 55, 35),
        ('bayna_print30_20261206_009', 14, 56, 31),
        ('l1u15_010', 15, 57, 30),
        ('bayna_textbook_v2u01_016', 16, 58, 30),
        ('bayna_textbook_v2u01_017', 17, 59, 35),
        ('editorial_verbs_learning_20261025_085', 18, 60, 43),
        ('bayna_textbook_v2u01_019', 19, 61, 39),
        ('bayna_textbook_v2u01_020', 20, 62, 39),
        ('bayna_textbook_v2u01_021', 21, 63, 39),
        ('editorial_verbs_learning_20261025_034', 22, 64, 43),
        ('bayna_textbook_v2u01_023', 23, 65, 39),
        ('bayna_textbook_v2u01_024', 24, 66, 39),
        ('bayna_textbook_v2u01_025', 25, 67, 39),
        ('bayna_textbook_v2u01_026', 26, 68, 43),
        ('l2u11_031', 27, 69, 43),
        ('bayna_textbook_v2u01_028', 28, 70, 39),
        ('bayna_textbook_v2u01_029', 29, 71, 30),
        ('l1u3_034', 30, 72, 0),
        ('bayna_textbook_v2u01_031', 31, 73, 43),
        ('bayna_textbook_v2u01_032', 32, 74, 35),
        ('l1u15_036', 33, 75, 35),
        ('l2u03_001', 34, 76, 43),
        ('l3u10_027', 35, 77, 30),
        ('bayna_textbook_v2u01_036', 36, 78, 43),
        ('l3u04_018', 37, 79, 30),
        ('bayna_textbook_v2u01_038', 38, 80, 35),
        ('bayna_textbook_v2u01_039', 39, 81, 43),
        ('bayna_textbook_v2u01_040', 40, 82, 39),
        ('l2u01_035', 41, 35, 30),
        ('bayna_textbook_v2u01_042', 42, 83, 33),
        ('bayna_textbook_v2u01_043', 43, 84, 35),
        ('level1_topic1_030', 44, 85, 43),
        ('bayna_textbook_v2u01_045', 45, 86, 35),
        ('bayna_textbook_v1u15_042', 46, 87, 35),
        ('bayna_textbook_v2u01_047', 47, 88, 0),
        ('l3u05_002', 48, 89, 30),
        ('bayna_textbook_v2u01_049', 49, 90, 43),
        ('bayna_textbook_v2u01_050', 50, 91, 39),
        ('bayna_textbook_v2u01_051', 51, 92, 39),
        ('bayna_textbook_v1u16_035', 52, 93, 42),
        ('bayna_textbook_v1u5_039', 53, 94, 34),
        ('bayna_textbook_v2u01_054', 54, 95, 39),
        ('bayna_textbook_v1u11_031', 55, 96, 39),
        ('l1u15_037', 56, 97, 35),
        ('ind_adjective_context_20261025_005', 57, 98, 43),
        ('bayna_textbook_v2u01_058', 58, 99, 30),
        ('bayna_textbook_v2u01_059', 59, 100, 30),
        ('bayna_print57_20261207_002', 60, 101, 43),
        ('bayna_textbook_v2u01_061', 61, 102, 39),
        ('bayna_textbook_v2u01_062', 62, 103, 43),
        ('l2u05_030', 63, 104, 35),
        ('editorial_daily_food_20261025_069', 64, 105, 35),
        ('l2u01_043', 65, 43, 35),
        ('bayna_textbook_v2u01_066', 66, 106, 0),
        ('bayna_textbook_v2u01_067', 67, 107, 35),
        ('bayna_textbook_v2u01_068', 68, 108, 43),
        ('bayna_textbook_v2u01_069', 69, 109, 39),
      ]) {
        final word = unit.singleWhere((word) => word.id == id);
        final ref = word.bookReferences.singleWhere(
          (ref) => isIndex(ref) && ref['printed_glossary_position'] == pos,
        );
        expect(ref['index'], ix);
        expect(ref['printed_glossary_page'], 200);
        expect(ref['pdf_glossary_page'], 228);
        expect(ref['printed_lesson_page'], pdf == 0 ? isNull : pdf - 28);
        expect(ref['pdf_lesson_page'], pdf == 0 ? isNull : pdf);
        if (pos == 1) {
          expect(word.bookReferences.any((ref) => ref['book'] == 3 && ref['chapter'] == 4), isTrue);
        }
        if (pos == 3) {
          expect(word.bookReferences.any((ref) => ref['book'] == 2 && ref['chapter'] == 3), isTrue);
        }
        if (pos == 4) {
          expect(word.additionalMeanings.any((meaning) => meaning.contains('بَدَأَ')), isTrue);
        }
      }
    },
  );
}
