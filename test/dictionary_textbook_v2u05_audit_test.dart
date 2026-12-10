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
      unorderedEquals(List.generate(9, (i) => i + 1)),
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
    expect(unit.length, 51);
    final optional = unit.singleWhere(
      (w) => w.id == 'ind_adjective_context_20261025_101',
    );
    expect(optional.antonyms, contains('إِلْزَامِيٌّ'));
  });
}
