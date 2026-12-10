import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Level two education index preserves confirmed forms and IDs', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 2, 5);
    bool isIndex(Map<String, dynamic> ref) =>
        ref['book'] == 2 &&
        ref['chapter'] == 5 &&
        ref['part'] == 1 &&
        ref['source_type'] == 'print_textbook_index_position';
    final refs = unit.expand((word) => word.bookReferences).where(isIndex);
    expect(
      refs.map((ref) => ref['printed_glossary_position']),
      unorderedEquals(List.generate(60, (i) => i + 1)),
    );
    for (final (id, pos, ix, pdf) in [
      ('bayna_print40_20261207_006', 1, 43, 135),
      ('l2u06_019', 2, 44, 131),
      ('bayna_scan_v1_108', 3, 45, 0),
      ('ind_adjective_context_20261025_101', 4, 46, 0),
      ('l2u06_036', 5, 47, 139),
      ('bayna_scan_v1_459', 6, 48, 139),
      ('bayna_print35_20261206_004', 7, 49, 136),
      ('editorial_daily_education_20261025_067', 8, 50, 126),
      ('l2u09_029', 9, 51, 131),
      ('bayna_print34_20261206_010', 10, 52, 139),
      ('bayna_print36_20261206_006', 11, 53, 126),
      ('bayna_print36_20261206_014', 12, 54, 135),
      ('bayna_textbook_v2u05_013', 13, 55, 132),
      ('bayna_textbook_v2u05_014', 14, 56, 139),
      ('bayna_textbook_v2u05_015', 15, 57, 135),
      ('l1u4_023', 16, 58, 135),
      ('bayna_textbook_v2u05_017', 17, 59, 139),
      ('l2u07_032', 18, 60, 135),
      ('l2u05_012', 19, 12, 131),
      ('l2u08_012', 20, 61, 126),
      ('bayna_textbook_v2u05_021', 21, 62, 139),
      ('bayna_textbook_v2u05_022', 22, 63, 139),
      ('bayna_textbook_v2u05_023', 23, 64, 126),
      ('bayna_textbook_v2u05_024', 24, 65, 139),
      ('bayna_textbook_v2u05_025', 25, 66, 135),
      ('bayna_textbook_v2u05_026', 26, 67, 139),
      ('bayna_textbook_v2u05_027', 27, 68, 126),
      ('bayna_textbook_v2u05_028', 28, 69, 139),
      ('l2u09_009', 29, 70, 135),
      ('ind_noun_education_20261025_001', 30, 71, 139),
      ('bayna_textbook_v2u05_031', 31, 72, 0),
      ('bayna_textbook_v2u05_032', 32, 73, 139),
      ('bayna_textbook_v2u05_033', 33, 74, 139),
      ('ind_noun_education_20261025_072', 34, 75, 139),
      ('editorial_verbs_social_20261025_050', 35, 76, 126),
      ('ind_noun_education_20261025_002', 36, 77, 139),
      ('l1u15_001', 37, 78, 0),
      ('bayna_textbook_v2u05_038', 38, 79, 126),
      ('l2u12_013', 39, 80, 139),
      ('bayna_textbook_v2u05_040', 40, 81, 135),
      ('bayna_textbook_v2u05_041', 41, 82, 126),
      ('bayna_textbook_v2u05_042', 42, 83, 131),
      ('editorial_time_20261026_036', 43, 84, 0),
      ('editorial_astronomy_20261025_001', 44, 85, 135),
      ('l1u13_016', 45, 86, 126),
      ('bayna_textbook_v2u05_046', 46, 87, 126),
      ('bayna_textbook_v2u05_047', 47, 88, 126),
      ('bayna_textbook_v1u12_029', 48, 89, 135),
      ('bayna_textbook_v2u05_049', 49, 90, 126),
      ('bayna_textbook_v2u05_050', 50, 91, 126),
      ('ind_noun_education_20261025_071', 51, 92, 139),
      ('bayna_textbook_v2u05_052', 52, 93, 0),
      ('level1_topic1_044', 53, 94, 139),
      ('bayna_textbook_v2u05_054', 54, 95, 139),
      ('bayna_textbook_v2u05_055', 55, 96, 0),
      ('bayna_textbook_v2u05_056', 56, 97, 139),
      ('bayna_textbook_v2u05_057', 57, 98, 0),
      ('bayna_textbook_v2u05_058', 58, 99, 126),
      ('editorial_verbs_learning_20261025_029', 59, 100, 126),
      ('bayna_textbook_v2u05_060', 60, 101, 126),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) => isIndex(ref) && ref['printed_glossary_position'] == pos,
      );
      expect(ref['index'], ix);
      expect(ref['printed_glossary_page'], 201);
      expect(ref['pdf_glossary_page'], 229);
      expect(ref['printed_lesson_page'], pdf == 0 ? isNull : pdf - 28);
      expect(ref['pdf_lesson_page'], pdf == 0 ? isNull : pdf);
    }
    expect(unit.length, 101);
    final listedAccusative = unit.singleWhere(
      (word) => word.id == 'bayna_textbook_v2u05_055',
    );
    expect(listedAccusative.arabic, 'مُسْتَوِيًا');
    expect(listedAccusative.bookReferences.single['pdf_lesson_page'], isNull);
    final optional = unit.singleWhere(
      (w) => w.id == 'ind_adjective_context_20261025_101',
    );
    expect(optional.antonyms, contains('إِلْزَامِيٌّ'));
  });
}
