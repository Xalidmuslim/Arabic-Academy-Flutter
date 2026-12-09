import 'dart:convert';
import 'dart:io';

import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Housing index records retain existing cards and exact scan order', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List<dynamic>)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 1, 3);
    final indexed = unit.expand((word) => word.bookReferences).where((ref) =>
        ref['book'] == 1 &&
        ref['part'] == 1 &&
        ref['chapter'] == 3 &&
        ref['source_type'] == 'print_textbook_index_position');
    expect(indexed.map((ref) => ref['printed_glossary_position']),
        unorderedEquals(List.generate(7, (i) => i + 1)));
    for (final (id, position, index, page) in const [
      ('l1u3_012', 1, 12, 82),
      ('l1u3_048', 2, 48, 85),
      ('l1u3_047', 3, 47, 85),
      ('l1u3_023', 4, 23, 82),
      ('l1u3_032', 5, 32, 82),
      ('l1u3_050', 6, 50, 85),
      ('l1u3_015', 7, 15, 83),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere((r) =>
          r['source_type'] == 'print_textbook_index_position' &&
          r['book'] == 1 &&
          r['part'] == 1 &&
          r['chapter'] == 3);
      expect(ref['index'], index);
      expect(ref['printed_glossary_position'], position);
      expect(ref['printed_glossary_page'], 235);
      expect(ref['pdf_glossary_page'], 257);
      expect(ref['printed_lesson_page'], page - 22);
      expect(ref['pdf_lesson_page'], page);
    }
  });
}
