import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Prayer index preserves both meanings of sorry and original IDs', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List<dynamic>)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 1, 6);
    bool isIndex(Map<String, dynamic> ref) =>
        ref['book'] == 1 &&
        ref['part'] == 1 &&
        ref['chapter'] == 6 &&
        ref['source_type'] == 'print_textbook_index_position';
    final indexed = unit.expand((word) => word.bookReferences).where(isIndex);
    expect(
      indexed.map((ref) => ref['printed_glossary_position']),
      unorderedEquals(List.generate(3, (i) => i + 1)),
    );
    for (final (id, position, index, page) in const [
      ('l1u6_012', 1, 12, 158),
      ('bayna_textbook_v1u6_002', 2, 34, 162),
      ('bayna_scan_v1_516', 3, 35, 162),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(isIndex);
      expect(ref['index'], index);
      expect(ref['printed_glossary_position'], position);
      expect(ref['printed_glossary_page'], 236);
      expect(ref['pdf_glossary_page'], 258);
      expect(ref['printed_lesson_page'], page - 22);
      expect(ref['pdf_lesson_page'], page);
      if (position == 2) {
        expect(word.arabic, 'آسِفٌ');
        expect(word.additionalMeanings, hasLength(1));
        expect(word.synonyms, anyElement(startsWith('نَادِمٌ')));
      }
    }
  });
}
