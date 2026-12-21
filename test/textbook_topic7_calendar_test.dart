import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Study counts the illustrated calendar months without duplicates', () {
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
    const values = <String, (int, String)>{
      'bayna_textbook_v1u16_041': (1, 'مُحَرَّم'),
      'bayna_textbook_v1u16_027': (2, 'صَفَر'),
      'bayna_textbook_v1u16_019': (7, 'رَجَب'),
      'l1u7_030': (8, 'شَعْبَان'),
      'l1u7_031': (9, 'رَمَضَان'),
      'bayna_textbook_v1u16_025': (10, 'شَوَّال'),
    };
    final unit = catalog.topic(1, 7);
    expect(unit.length, greaterThanOrEqualTo(69));
    expect(catalog.coveredPositions(1, 7), 42);
    for (final entry in values.entries) {
      final card = unit.singleWhere((w) => w.id == entry.key);
      final ref = card.bookReferences.singleWhere(
        (r) => r['book'] == 1 && r['chapter'] == 7,
      );
      expect(ref['lesson60_calendar_month_number'], entry.value.$1);
      expect(ref['lesson60_calendar_label'], entry.value.$2);
      expect(ref['lesson60_calendar_pdf_page'], 200);
      expect(ref['lesson60_calendar_printed_page'], 178);
      if (card.id == 'l1u7_030' || card.id == 'l1u7_031') {
        expect(ref.containsKey('printed_glossary_position'), isTrue);
      } else {
        expect(ref.containsKey('printed_glossary_position'), isFalse);
        expect(ref['source_type'], 'print_textbook_lesson_word');
      }
    }
    expect(unit.any((w) => w.id == 'l1u10_006'), isFalse);
  });
}
