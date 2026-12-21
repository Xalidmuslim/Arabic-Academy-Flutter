import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Study retains three separate interrogative cards from its models', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final catalog = TextbookCatalog(
      decodeAndMergeCorpora(
        (manifest['files'] as List<dynamic>)
            .cast<String>()
            .map((path) => File(path).readAsStringSync())
            .toList(),
      ),
    );
    final unit = catalog.topic(1, 7);
    expect(unit.length, greaterThanOrEqualTo(135));
    expect(catalog.coveredPositions(1, 7), 42);
    for (final (id, label, item, extra) in [
      ('l1u3_043', 'كَمْ', 6, 8),
      ('bayna_print38_20261206_014', 'أَيْنَ', 7, 18),
      ('l1u3_044', 'أَيِّ', 3, 4),
    ]) {
      final card = unit.singleWhere((w) => w.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) =>
            r['book'] == 1 &&
            r['chapter'] == 7 &&
            r['printed_lesson_label'] == label,
      );
      expect(ref['printed_exercise_item'], item);
      expect(ref['additional_printed_exercise_item'], extra);
      expect(ref['source_type'], 'print_textbook_lesson_word');
      expect(ref.containsKey('printed_glossary_position'), isFalse);
      expect(ref.containsKey('editorial_vocalized_answer'), isFalse);
    }
  });
}
