import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Study reuses five attested university and classroom nouns', () {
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
    expect(unit.length, greaterThanOrEqualTo(115));
    expect(catalog.coveredPositions(1, 7), 42);
    for (final (id, label, pdf, ex) in [
      ('demo5', 'جَامِعَة', 195, 4),
      ('l1u7_018', 'التَّرْبِيَة', 203, 5),
      ('l1u7_019', 'الطِّبّ', 203, 5),
      ('l1u7_003', 'جَدْوَلٌ دِرَاسِيٌّ', 187, null),
      ('l1u7_006', 'مَوَادُّ دِرَاسِيَّةٌ', 187, null),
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
