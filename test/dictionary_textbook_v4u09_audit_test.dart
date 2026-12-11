import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Fourth-level unit 9 preserves the first eleven original positions', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .map((path) => File(path as String).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 4, 9);
    final expected = <String>[
      'bayna_print02_restored_20261118_007',
      'bayna_scan_v1_023',
      'bayna_scan_v1_161',
      'bayna_scan_v1_333',
      'bayna_scan_v1_395',
      'ind_adjective_context_20261025_057',
      'bayna_scan_v1_553',
      'l2u11_034',
      'l2u08_007',
      'bayna_print34_20261206_007',
      'bayna_print36_20261206_018',
    ];
    final exact = ['آتِيَةٌ','أثار / يُثيرُ','الأَديانِ','أشمَلَ','أطْرافِ','اقتِصادِيّ','أقْصى','آمَنَ','الإنجاز','أنْماطَ','أوسَعَ'];
    for (var i = 0; i < expected.length; i++) {
      final card = unit.singleWhere((w) => w.id == expected[i]);
      final ref = card.bookReferences.singleWhere(
        (r) =>
            r['source_type'] == 'print_textbook_index_position' &&
            r['book'] == 4 &&
            r['part'] == 2 &&
            r['chapter'] == 9,
      );
      expect(ref['printed_headword'], exact[i]);
      expect(ref['printed_glossary_position'], i + 1);
      expect(ref['index'], 26 + i);
      expect(ref['printed_glossary_page'], 434);
      expect(ref['pdf_glossary_page'], 218);
      expect(ref['printed_lesson_page'], 237);
      expect(ref['pdf_lesson_page'], 21);
    }
    final refs = unit
        .expand((w) => w.bookReferences)
        .where(
          (r) =>
              r['source_type'] == 'print_textbook_index_position' &&
              r['book'] == 4 &&
              r['part'] == 2 &&
              r['chapter'] == 9,
        );
    expect(
      refs.map((r) => r['printed_glossary_position']),
      unorderedEquals(List.generate(11, (i) => i + 1)),
    );
  });
}
