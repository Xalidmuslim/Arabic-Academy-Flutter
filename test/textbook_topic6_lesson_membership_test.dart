import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Prayer preserves print coverage and distinct witnessed words', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final catalog = TextbookCatalog(words);
    final ids = catalog.topic(1, 6).map((w) => w.id).toList();
    expect(catalog.coveredPositions(1, 6), 37);
    expect(ids, hasLength(36));
    expect(ids.toSet(), hasLength(ids.length));
    expect(ids, containsAll(['l1u4_001', 'l1u6_021', 'l1u6_032']));
    const ordinals = [
      'bayna_print37_20261206_008',
      'bayna_textbook_v1u4_010',
      'bayna_textbook_v1u4_009',
      'bayna_textbook_v1u4_013',
      'bayna_textbook_v1u3_020',
      'bayna_textbook_v1u6_014',
      'bayna_textbook_v1u6_013',
      'bayna_textbook_v1u6_010',
      'bayna_textbook_v1u6_009',
      'bayna_textbook_v1u6_020',
    ];
    expect(ids, containsAll(ordinals));
    for (final (offset, id) in ordinals.indexed) {
      final word = words.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) =>
            ref['book'] == 1 &&
            ref['chapter'] == 6 &&
            ref['verified_textbook_witness_type'] ==
                'illustrated_ordinal_label',
      );
      expect(ref['pictured_number'], offset + 1);
      expect(ref['printed_lesson_page'], 143);
      expect(ref['pdf_lesson_page'], 165);
      expect(ref.containsKey('printed_glossary_position'), offset >= 5);
      expect(ref['printed_lesson_label'], isNotEmpty);
      expect(ref.containsKey('verified_lesson_phrase'), isFalse);
    }
    final all = words.map((w) => w.id);
    for (final id in [
      'bayna_textbook_v1u6_004',
      'bayna_textbook_v1u6_005',
      'bayna_textbook_v1u6_007',
      'bayna_textbook_v1u6_011',
      'bayna_textbook_v1u6_024',
      'bayna_textbook_v1u6_031',
      'bayna_textbook_v1u6_032',
    ]) {
      expect(ids, isNot(contains(id)));
      expect(all, contains(id));
    }
  });
}
