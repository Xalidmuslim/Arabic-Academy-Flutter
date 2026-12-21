import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Study counts four independent vocalization prompts', () {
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
    expect(unit.length, greaterThanOrEqualTo(119));
    expect(catalog.coveredPositions(1, 7), 42);
    for (final (id, label, pdf, ex) in [
      ('l1u9_004', 'قلم', 209, 3),
      ('bayna_textbook_v1u1_044', 'واحد', 209, 3),
      ('bayna_print40_20261207_010', 'اثنان', 209, 3),
      ('bayna_textbook_v1u2_011', 'تسعة', 209, 3),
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
    for (final (id, pdf) in [
      ('l1u7_009', 192),
      ('bayna_print38_20261206_004', 192),
    ]) {
      final w = unit.singleWhere((w) => w.id == id);
      expect(
        w.bookReferences.any(
          (r) =>
              r['book'] == 1 &&
              r['chapter'] == 7 &&
              r['supplemental_exercise_pdf_page'] == pdf,
        ),
        isTrue,
      );
    }
    expect(
      unit.any(
        (w) =>
            w.id == 'bayna_print237_right_20261215_483' || w.id == 'l1u3_024',
      ),
      isFalse,
    );
  });
}
