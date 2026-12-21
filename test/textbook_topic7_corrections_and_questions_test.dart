import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Study records correction answers separately from printed prompts', () {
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
    expect(unit.length, greaterThanOrEqualTo(132));
    expect(catalog.coveredPositions(1, 7), 42);
    for (final (id, pdf, item, answer) in [
      ('level1_topic1_004', 209, 1, 'حَالُكِ'),
      ('level1_topic1_048', 209, 3, 'هَذَا'),
      ('bayna_textbook_v1u1_037', 209, 6, 'نَعَمْ'),
      ('l1u4_027', 191, 1, null),
      ('l1u4_024', 191, 2, null),
      ('l1u4_029', 203, 6, null),
      ('l1u3_028', 203, 9, null),
    ]) {
      final card = unit.singleWhere((w) => w.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) =>
            r['book'] == 1 && r['chapter'] == 7 && r['pdf_lesson_page'] == pdf,
      );
      expect(ref['printed_exercise_item'], item);
      expect(ref['printed_lesson_page'], pdf - 22);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
      expect(ref['editorial_vocalized_answer'], answer);
      if (answer != null) {
        expect(ref['printed_lesson_label'], isNot(answer));
        expect(ref.containsKey('verified_lesson_phrase'), isFalse);
      }
    }
  });
}
