import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Fourth-level unit 4 verifies the opening glossary positions', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .map((path) => File(path as String).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 4, 4);
    for (final (id, pos, exact) in const [
      ('bayna_scan_v1_071', 1, 'أحاطَ / تُحيطُ'),
      ('bayna_print42_20261207_001', 2, 'الاحْتلال'),
      ('bayna_print04_08_restored_20261118_004', 3, 'أُحُد'),
      ('bayna_scan_v1_175', 4, 'الأَراضي'),
      ('bayna_scan_v1_183', 5, 'أَرْجاءِ'),
    ]) {
      final card = unit.singleWhere((w) => w.id == id);
      final ref = card.bookReferences.singleWhere(
        (ref) =>
            ref['source_type'] == 'print_textbook_index_position' &&
            ref['book'] == 4 &&
            ref['part'] == 1 &&
            ref['chapter'] == 4 &&
            ref['printed_glossary_position'] == pos,
      );
      expect(ref['printed_headword'], exact);
      expect(ref['printed_glossary_page'], 200);
      expect(ref['pdf_glossary_page'], 218);
      expect(ref['printed_lesson_page'], 69);
      expect(ref['pdf_lesson_page'], 87);
      expect(ref['index'], 36 + pos);
    }
    expect(unit.any((w) => w.id == 'bayna_scan_v1_076'), isFalse);
    final positions =
        unit
            .expand((word) => word.bookReferences)
            .where(
              (ref) =>
                  ref['source_type'] == 'print_textbook_index_position' &&
                  ref['book'] == 4 &&
                  ref['part'] == 1 &&
                  ref['chapter'] == 4,
            )
            .map((r) => r['printed_glossary_position'] as int)
            .toList()
          ..sort();
    expect(positions, [1, 2, 3, 4, 5]);
  });
}
