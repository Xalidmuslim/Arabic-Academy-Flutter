import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Hobbies index distinguishes forms and preserves original identities',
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
      final unit = filterWordsByChapter(words, 1, 12);
      bool isIndex(Map<String, dynamic> ref) =>
          ref['book'] == 1 &&
          ref['chapter'] == 12 &&
          ref['part'] == 2 &&
          ref['source_type'] == 'print_textbook_index_position';
      final refs = unit.expand((word) => word.bookReferences).where(isIndex);
      expect(
        refs.map((ref) => ref['printed_glossary_position']),
        unorderedEquals(List.generate(5, (i) => i + 1)),
      );
      for (final (id, pos, ix, pdf) in const [
        ('bayna_scan_v1_070', 1, 30, 108),
        ('l1u12_024', 2, 24, 108),
        ('bayna_textbook_v1u12_003', 3, 31, 104),
        ('bayna_textbook_v1u12_004', 4, 32, 109),
        ('bayna_print38_20261206_002', 5, 33, 108),
      ]) {
        final word = unit.singleWhere((word) => word.id == id);
        final ref = word.bookReferences.singleWhere(
          (ref) => isIndex(ref) && ref['printed_glossary_position'] == pos,
        );
        expect(ref['index'], ix);
        expect(ref['printed_glossary_page'], 475);
        expect(ref['pdf_glossary_page'], 259);
        expect(ref['printed_lesson_page'], pdf + 216);
        expect(ref['pdf_lesson_page'], pdf);
        if (pos == 1 || pos == 5) {
          expect(word.additionalMeanings, isNotEmpty);
        }
        if (pos == 4) {
          expect(word.arabic, 'أَهْوَى');
          expect(word.synonyms.single, contains('أُحِبُّ'));
        }
      }
    },
  );
}
