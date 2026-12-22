import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Work index contains all positions but no independent phrase cards', () {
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
    final positions = <int, String>{};
    for (final word in words) {
      for (final ref in word.bookReferences) {
        if (ref['book'] == 1 &&
            ref['chapter'] == 8 &&
            ref['source_type'] == 'print_textbook_index_position') {
          final p = ref['printed_glossary_position'] as int;
          expect(positions.containsKey(p), isFalse);
          expect(ref['pdf_glossary_page'], 258);
          expect(ref['printed_glossary_page'], 236);
          positions[p] = word.id;
        }
      }
    }
    const phrases = {4, 19, 20, 21, 22, 24, 25};
    expect(positions.keys, unorderedEquals(List.generate(29, (i) => i + 1)));
    expect(positions[6], positions[7]);
    expect(positions[7], positions[8]);
    expect(catalog.coveredPositions(1, 8), 29);
    final visible = catalog.topic(1, 8).map((w) => w.id).toSet();
    for (final p in phrases) {
      expect(visible, isNot(contains(positions[p])));
    }
    expect(
      visible,
      containsAll(
        positions.entries
            .where((e) => !phrases.contains(e.key))
            .map((e) => e.value)
            .toSet(),
      ),
    );
  });
}
