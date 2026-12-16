import 'dart:convert';
import 'dart:io';

import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Corrected elbow vocalization keeps the existing card ID and reference',
    () {
      final manifest =
          jsonDecode(
                File('assets/data/corpus_manifest.json').readAsStringSync(),
              )
              as Map<String, dynamic>;
      final words = decodeAndMergeCorpora(
        (manifest['files'] as List<dynamic>)
            .cast<String>()
            .map((path) => File(path).readAsStringSync())
            .toList(),
      );
      final entry = words.singleWhere((w) => w.id == 'l4u15_005');
      expect(entry.arabic, 'مِرْفَقٌ');
      expect(entry.isInChapter(4, 15), isTrue);
      expect(words.where((w) => w.arabic == 'مِرْفَقٌ').length, 1);
      expect(words.any((w) => w.arabic == 'مَرْفَقٌ'), isFalse);
      expect(entry.additionalMeanings.join(' '), contains('الْمَفْصِلُ'));
    },
  );
}
