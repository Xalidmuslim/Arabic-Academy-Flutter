import 'dart:convert';
import 'dart:io';

import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Printed senses augment stable textbook cards without changing their meaning',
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
      final neighborhood = words.singleWhere((word) => word.id == 'l1u3_001');
      expect(neighborhood.meaning, contains('مَدِينَة'));
      expect(neighborhood.isInChapter(1, 3), isTrue);
      expect(neighborhood.additionalMeanings, anyElement(contains('حَيَاةٌ')));
      expect(
        words.where((word) => word.arabic == neighborhood.arabic),
        hasLength(1),
      );

      final feminine = words.singleWhere(
        (word) => word.id == 'bayna_textbook_v3u14_036',
      );
      expect(feminine.meaning, contains('صِفَةٌ'));
      expect(feminine.additionalMeanings, anyElement(contains('الزَّوَاحِفِ')));
      expect(feminine.isInChapter(3, 14), isTrue);

      final around = words.singleWhere(
        (word) => word.id == 'bayna_textbook_v1u14_016',
      );
      final year = words.singleWhere(
        (word) => word.id == 'bayna_print125_20261213_011',
      );
      expect(around.arabic, 'حَوْلَ');
      expect(year.arabic, 'حَوْلٌ');
      expect(year.bookReferences, isEmpty);
    },
  );
}
