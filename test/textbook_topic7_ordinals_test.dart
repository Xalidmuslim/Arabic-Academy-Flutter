import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Study includes eight independently illustrated ordinal cards', () {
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
    const expected = <String, (int, String)>{
      'bayna_print37_20261206_015': (1, 'الْأُولَى'),
      'bayna_textbook_v1u4_010': (2, 'الثَّانِيَة'),
      'bayna_textbook_v1u4_009': (3, 'الثَّالِثَة'),
      'bayna_textbook_v1u4_013': (4, 'الرَّابِعَة'),
      'bayna_textbook_v1u3_020': (5, 'الْخَامِسَة'),
      'bayna_textbook_v1u6_014': (6, 'السَّادِسَة'),
      'bayna_textbook_v1u4_015': (7, 'السَّابِعَة'),
      'bayna_textbook_v1u6_020': (10, 'الْعَاشِرَة'),
    };
    final unit = catalog.topic(1, 7);
    expect(unit.length, greaterThanOrEqualTo(41));
    expect(catalog.coveredPositions(1, 7), 42);
    for (final entry in expected.entries) {
      final card = unit.singleWhere((w) => w.id == entry.key);
      final ref = card.bookReferences.singleWhere(
        (r) =>
            r['book'] == 1 &&
            r['chapter'] == 7 &&
            r['source_type'] == 'print_textbook_lesson_word',
      );
      expect(ref['pdf_lesson_page'], 193);
      expect(ref['printed_lesson_page'], 171);
      expect(ref['printed_lesson_label'], entry.value.$2);
      expect(ref['printed_ordinal_number'], entry.value.$1);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
    }
    expect(unit.any((w) => w.id == 'editorial_time_20261026_004'), isFalse);
  });
}
