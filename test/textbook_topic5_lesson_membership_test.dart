import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Food and drink includes witnessed lesson words without fabricating index positions',
    () {
      final manifest =
          jsonDecode(
                File('assets/data/corpus_manifest.json').readAsStringSync(),
              )
              as Map<String, dynamic>;
      final words = decodeAndMergeCorpora(
        (manifest['files'] as List)
            .cast<String>()
            .map((path) => File(path).readAsStringSync())
            .toList(),
      );
      final catalog = TextbookCatalog(words);
      final ids = catalog.topic(1, 5).map((w) => w.id).toList();
      const lessonIds = [
        'l1u5_035',
        'bayna_textbook_v1u1_037',
        'bayna_textbook_v1u3_033',
      ];
      expect(catalog.coveredPositions(1, 5), 55);
      expect(ids, hasLength(57));
      expect(ids, containsAllInOrder(lessonIds));
      expect(ids.toSet(), hasLength(ids.length));
      expect(ids, isNot(contains('l1u5_032')));
      expect(
        filterWordsByChapter(words, 1, 5).map((w) => w.id),
        containsAll(lessonIds),
      );
    },
  );
}
