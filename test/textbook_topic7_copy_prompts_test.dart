import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Study reuses six isolated words from the copying exercise', () {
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
    final unit = catalog.topic(1, 7);
    expect(unit.length, greaterThanOrEqualTo(125));
    expect(catalog.coveredPositions(1, 7), 42);
    for (final (id, label, pdf, ex) in [
      ('l1u4_025', 'كَيْفَ', 209, 2),
      ('level1_topic1_050', 'هُوَ', 209, 2),
      ('l1u4_032', 'مِنْ', 209, 2),
      ('level1_topic1_052', 'أَنْتَ', 209, 2),
      ('bayna_print32_20261206_013', 'أَنْتِ', 209, 2),
      ('l1u4_028', 'هَلْ', 209, 2),
    ]) {
      final card = unit.singleWhere(
        (w) => w.bookReferences.any(
          (r) =>
              r['book'] == 1 &&
              r['chapter'] == 7 &&
              r['pdf_lesson_page'] == pdf &&
              r['printed_lesson_label'] == label,
        ),
      );
      expect(card.id, id);
      final ref = card.bookReferences.singleWhere(
        (r) =>
            r['book'] == 1 &&
            r['chapter'] == 7 &&
            r['pdf_lesson_page'] == pdf &&
            r['printed_lesson_label'] == label,
      );
      expect(ref['printed_exercise_number'], ex);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
      expect(ref['printed_lesson_page'], pdf - 22);
    }
  });
}
