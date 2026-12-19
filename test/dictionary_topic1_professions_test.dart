import 'dart:convert';
import 'dart:io';

import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Verified lesson words join Topic 1 without taking index slots', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List<dynamic>)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final catalog = TextbookCatalog(words);
    expect(catalog.coveredPositions(1, 1), 48);
    const professions = {
      'demo7',
      'demo_new0',
      'demo4',
      'bayna_textbook_v1u1_lesson_102',
      'l4u16_022',
      'bayna_textbook_v1u6_033',
    };
    final topic = catalog.topic(1, 1);
    expect(
      topic.where((w) => professions.contains(w.id)).map((w) => w.id),
      unorderedEquals(professions),
    );
    expect(topic.length, 65);
    expect(catalog.extras.any((w) => professions.contains(w.id)), isFalse);
    expect(catalog.topic(1, 2).any((w) => w.id == 'demo7'), isTrue);
    expect(catalog.topic(1, 8).any((w) => w.id == 'demo_new0'), isTrue);
  });
}
