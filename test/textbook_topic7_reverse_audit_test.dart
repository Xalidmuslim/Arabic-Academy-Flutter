import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Every visible Study card traces to the reviewed edition', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List<dynamic>)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final catalog = TextbookCatalog(words);
    final visible = catalog.topic(1, 7).map((w) => w.id).toSet();
    const phrases = {11, 13, 25, 31, 32, 33, 39, 42};
    const source =
        'https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page=';
    final positions = <int, String>{};
    final indexed = <String>{};
    final lessons = <String>{};
    final listeningAppendix = <String>{};
    final physicalPages = <int>{};
    for (final word in words) {
      for (final ref in word.bookReferences) {
        if (ref['book'] != 1 ||
            ref['chapter'] != 7 ||
            !isVerifiedTextbookReference(ref)) {
          continue;
        }
        expect(ref['part'], 1, reason: word.id);
        final pdf = ref['pdf_lesson_page'] as int;
        expect(ref['printed_lesson_page'], pdf - 22, reason: word.id);
        if (ref['source_type'] == 'print_textbook_index_position') {
          final position = ref['printed_glossary_position'] as int;
          expect(positions.containsKey(position), isFalse, reason: word.id);
          positions[position] = word.id;
          expect(pdf, inInclusiveRange(186, 210), reason: word.id);
          expect(ref['pdf_glossary_page'], 258);
          expect(ref['printed_glossary_page'], 236);
          expect(ref['source_url'], '${source}258');
          if (!phrases.contains(position)) indexed.add(word.id);
        } else {
          expect(ref['source_type'], 'print_textbook_lesson_word');
          expect(ref['source_url'], '$source$pdf');
          expect(
            ref['printed_lesson_label'] ?? ref['printed_headword'],
            isA<String>(),
          );
          if (pdf == 276) {
            expect(ref['printed_exercise_number'], 4);
            expect(ref['verified_lesson_phrase'], isA<String>());
            listeningAppendix.add(word.id);
          } else {
            expect(pdf, inInclusiveRange(186, 210), reason: word.id);
            physicalPages.add(pdf);
          }
          lessons.add(word.id);
        }
      }
    }
    expect(positions.keys, unorderedEquals(List.generate(42, (i) => i + 1)));
    expect(positions[15], positions[16], reason: 'plural links to the same ID');
    expect(indexed, hasLength(33));
    expect(lessons.length, greaterThanOrEqualTo(108));
    expect(physicalPages, containsAll([186, 207, 209, 210]));
    expect(
      listeningAppendix,
      unorderedEquals([
        'l1u4_034',
        'bayna_textbook_v1u2_018',
        'bayna_textbook_v1u2_019',
      ]),
    );
    expect(visible, unorderedEquals({...indexed, ...lessons}));
    for (final phrase in phrases) {
      expect(visible, isNot(contains(positions[phrase])));
    }
    expect(catalog.coveredPositions(1, 7), 42);
  });
}
