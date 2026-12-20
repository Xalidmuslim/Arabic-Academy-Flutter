import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Housing shows separately witnessed words without moving index positions',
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
      const lessonIds = [
        'l1u2_026',
        'bayna_textbook_v1u16_041',
        'bayna_print37_20261206_008',
        'bayna_textbook_v1u4_010',
        'bayna_textbook_v1u4_009',
        'bayna_textbook_v1u4_013',
        'bayna_textbook_v1u6_014',
        'bayna_textbook_v1u6_013',
        'bayna_textbook_v1u1_037',
        'l1u6_031',
        'l1u6_032',
        'bayna_textbook_v1u1_013',
        'bayna_print09_13_restored_20261119_006',
        'l1u3_044',
      ];
      expect(
        catalog.topic(1, 3).map((w) => w.id),
        containsAllInOrder(lessonIds),
      );
      expect(
        filterWordsByChapter(words, 1, 3).map((w) => w.id),
        containsAll(lessonIds),
      );
      expect(catalog.coveredPositions(1, 3), 52);
      expect(catalog.topic(1, 3), hasLength(61));
      expect(
        catalog.topic(1, 1).where((w) => w.id == 'bayna_textbook_v1u1_013'),
        hasLength(1),
      );
      expect(
        catalog.topic(1, 5).where((w) => w.id == 'bayna_textbook_v1u1_013'),
        hasLength(1),
      );
      expect(
        catalog.topic(1, 3).map((w) => w.id),
        isNot(contains('bayna_scan_v1_179')),
      );
      for (final id in lessonIds) {
        expect(catalog.topic(1, 3).where((w) => w.id == id), hasLength(1));
      }
      expect(
        catalog.topic(1, 2).where((w) => w.id == 'l1u2_026'),
        hasLength(1),
      );
    },
  );
}
