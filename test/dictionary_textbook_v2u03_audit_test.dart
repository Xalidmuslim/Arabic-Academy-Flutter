import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Level two married life index preserves confirmed forms and IDs',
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
      final unit = filterWordsByChapter(words, 2, 3);
      bool isIndex(Map<String, dynamic> ref) =>
          ref['book'] == 2 &&
          ref['chapter'] == 3 &&
          ref['part'] == 1 &&
          ref['source_type'] == 'print_textbook_index_position';
      final refs = unit.expand((word) => word.bookReferences).where(isIndex);
      expect(
        refs.map((ref) => ref['printed_glossary_position']),
        unorderedEquals(List.generate(71, (i) => i + 1)),
      );
      for (final (id, pos, ix, pdf) in [
        ('bayna_print01_restored_20261118_002', 1, 43, 91),
        ('l3u13_002', 2, 44, 91),
        ('bayna_textbook_v2u03_003', 3, 45, 83),
        ('bayna_print42_20261207_010', 4, 46, 91),
        ('editorial_astronomy_20261025_064', 5, 47, 91),
        ('l4draft02_012', 6, 48, 91),
        ('level1_topic1_033', 7, 49, 83),
        ('bayna_scan_v1_505', 8, 50, 91),
        ('demo14', 9, 51, 91),
        ('bayna_textbook_v2u03_010', 10, 52, 91),
        ('bayna_print31_20261206_010', 11, 53, 91),
        ('l2u01_040', 12, 54, 87),
        ('l4independent_20261025_b_035', 13, 55, 0),
        ('bayna_textbook_v2u03_014', 14, 56, 87),
        ('editorial_earth_20261025_b_016', 15, 57, 83),
        ('bayna_textbook_v2u03_016', 16, 58, 78),
        ('l1u12_017', 17, 59, 91),
        ('bayna_textbook_v2u03_018', 18, 60, 78),
        ('l1u13_023', 19, 61, 91),
        ('l2u03_016', 20, 16, 83),
        ('level1_topic1_005', 21, 62, 83),
        ('bayna_textbook_v2u03_022', 22, 63, 87),
        ('bayna_textbook_v2u03_023', 23, 64, 78),
        ('bayna_textbook_v2u03_024', 24, 65, 78),
        ('demo27', 25, 66, 91),
        ('bayna_textbook_v1u14_022', 26, 67, 83),
        ('bayna_textbook_v2u03_027', 27, 68, 83),
        ('l1u14_015', 28, 69, 78),
        ('bayna_textbook_v2u03_029', 29, 70, 87),
        ('semantic_polysemy_20261025_060', 30, 71, 83),
        ('l2u12_001', 31, 72, 83),
        ('l2u12_007', 32, 73, 83),
        ('l2u01_037', 33, 74, 83),
        ('l2u01_011', 34, 75, 83),
        ('bayna_textbook_v2u03_035', 35, 76, 91),
        ('bayna_textbook_v2u03_036', 36, 77, 91),
        ('bayna_textbook_v2u03_037', 37, 78, 91),
        ('ind_noun_community_20261026_194', 38, 79, 83),
        ('l2u03_025', 39, 25, 83),
        ('bayna_textbook_v2u03_040', 40, 80, 83),
        ('bayna_textbook_v2u03_041', 41, 81, 83),
        ('bayna_textbook_v2u03_042', 42, 82, 87),
        ('bayna_textbook_v2u03_043', 43, 83, 83),
        ('l1u6_023', 44, 84, 89),
        ('l2u03_012', 45, 12, 91),
        ('bayna_textbook_v2u03_046', 46, 85, 78),
        ('bayna_textbook_v2u03_047', 47, 86, 87),
        ('bayna_textbook_v2u03_048', 48, 87, 78),
        ('bayna_textbook_v2u03_049', 49, 88, 78),
        ('bayna_textbook_v2u03_050', 50, 89, 78),
        ('bayna_textbook_v2u03_051', 51, 90, 87),
        ('bayna_textbook_v2u03_052', 52, 91, 78),
        ('bayna_textbook_v2u03_053', 53, 92, 91),
        ('bayna_textbook_v2u03_054', 54, 93, 83),
        ('ind_adjective_character_20261025_054', 55, 94, 78),
        ('bayna_textbook_v2u03_056', 56, 95, 87),
        ('bayna_textbook_v2u03_057', 57, 96, 0),
        ('bayna_textbook_v2u03_058', 58, 97, 91),
        ('bayna_textbook_v2u03_059', 59, 98, 91),
        ('bayna_textbook_v2u03_060', 60, 99, 91),
        ('bayna_textbook_v2u03_061', 61, 100, 87),
        ('bayna_textbook_v2u03_062', 62, 101, 91),
        ('bayna_textbook_v2u03_063', 63, 102, 87),
        ('bayna_textbook_v2u03_064', 64, 103, 93),
        ('bayna_textbook_v2u03_065', 65, 104, 91),
        ('l2u05_022', 66, 105, 83),
        ('bayna_textbook_v2u03_067', 67, 106, 91),
        ('l3u09_017', 68, 107, 78),
        ('l2u01_026', 69, 108, 91),
        ('l2u14_006', 70, 109, 91),
        ('l1u2_024', 71, 110, 91),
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
      }
      expect(unit.length, 110);
      expect(unit.any((word) => word.id == 'l2u03_037'), isTrue);
    },
  );
}
