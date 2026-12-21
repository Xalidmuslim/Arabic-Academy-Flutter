import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Study links seven individually attested lesson words to stable cards', () {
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
    const pages = <String, (int, int, int?)>{
      'demo26': (201, 1, 276),
      'l1u4_003': (201, 1, null),
      'l1u4_004': (201, 1, 276),
      'l1u4_012': (200, 4, 276),
      'l1u4_035': (201, 1, 276),
      'l1u4_034': (276, 4, 276),
      'l1u6_021': (202, 3, 276),
    };
    final unit = catalog.topic(1, 7);
    expect(unit.length, greaterThanOrEqualTo(76));
    expect(catalog.coveredPositions(1, 7), 42);
    for (final entry in pages.entries) {
      final card = unit.singleWhere((w) => w.id == entry.key);
      final ref = card.bookReferences.singleWhere(
        (r) =>
            r['book'] == 1 &&
            r['chapter'] == 7 &&
            r['source_type'] == 'print_textbook_lesson_word',
      );
      expect(ref['pdf_lesson_page'], entry.value.$1);
      expect(ref['printed_lesson_page'], entry.value.$1 - 22);
      expect(ref['printed_exercise_number'], entry.value.$2);
      expect(ref['lesson_audio_transcript_pdf_page'], entry.value.$3);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
    }
  });
}
