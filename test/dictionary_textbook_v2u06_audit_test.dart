import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Level two professions index verifies positions and preserves IDs', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 2, 6);
    bool isIndex(Map<String, dynamic> ref) =>
        ref['book'] == 2 &&
        ref['part'] == 1 &&
        ref['chapter'] == 6 &&
        ref['source_type'] == 'print_textbook_index_position';
    final refs = unit.expand((word) => word.bookReferences).where(isIndex);
    expect(
      refs.map((ref) => ref['printed_glossary_position']),
      unorderedEquals(List.generate(7, (i) => i + 1)),
    );
    for (final (id, pos, ix, pdf) in [
      ('bayna_scan_v1_011', 1, 41, 161),
      ('bayna_print41_20261207_006', 2, 42, 161),
      ('l2u11_022', 3, 43, 153),
      ('l1u11_018', 4, 44, 153),
      ('bayna_textbook_v2u06_005', 5, 45, 153),
      ('bayna_scan_v1_347', 6, 46, 161),
      ('l2u04_047', 7, 47, 153),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) => isIndex(ref) && ref['printed_glossary_position'] == pos,
      );
      expect(ref['index'], ix);
      expect(ref['printed_glossary_page'], 201);
      expect(ref['pdf_glossary_page'], 229);
      expect(ref['printed_lesson_page'], pdf - 28);
      expect(ref['pdf_lesson_page'], pdf);
    }
    expect(unit.length, 47);
    expect(unit.any((word) => word.arabic == 'أَصْلَحُ'), isFalse);
  });
}
