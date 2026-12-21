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
    expect(ids, hasLength(31));
    expect(ids.toSet(), hasLength(ids.length));
    expect(ids, containsAll(['l1u4_001', 'l1u6_021', 'l1u6_032']));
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
