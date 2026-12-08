import 'dart:convert';
import 'dart:io';

import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Unit 16 glossary references keep the original four card IDs', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List<dynamic>)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 16);
    for (final (id, pos) in const [
      ('l3u08_007', 1),
      ('level1_topic1_042', 2),
      ('editorial_verbs_learning_20261025_076', 3),
      ('bayna_scan_v1_186', 4),
    ]) {
      final word = unit.singleWhere((w) => w.id == id);
      final ref = word.bookReferences.singleWhere(
        (r) =>
            r['book'] == 3 &&
            r['chapter'] == 16 &&
            r['source_type'] == 'print_textbook_index_position',
      );
      expect(ref['printed_glossary_position'], pos);
      expect(ref['pdf_glossary_page'], 201);
      expect(ref['pdf_lesson_page'], 169);
      if (pos == 1) expect(word.isInChapter(3, 8), isTrue);
      if (pos == 2) expect(word.isInChapter(1, 1), isTrue);
      if (pos == 3) expect(word.meaning, contains('عَمَلٍ'));
    }
  });
}
