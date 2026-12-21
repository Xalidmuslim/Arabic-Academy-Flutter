import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Study includes selected place and verb labels from lesson 59', () {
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
    const expected = <String, (int, String, String)>{
      'demo1': (194, 'الْبَيْتُ', 'بَيْتٌ'),
      'l1u2_031': (194, 'الْمَسْجِدُ', 'مَسْجِدٌ'),
      'l1u3_005': (194, 'الشَّقَّةِ', 'شَقَّةٌ'),
      'l1u2_027': (194, 'الْغُرْفَةُ', 'غُرْفَةٌ'),
      'l1u2_026': (194, 'الْحَمَّامِ', 'حَمَّامٌ'),
      'l1u3_029': (195, 'تَسْكُنُ', 'سَكَنَ'),
      'l1u2_036': (195, 'تُصَلِّي', 'صَلَّى'),
      'l1u3_040': (195, 'تَنَامُ', 'نَامَ'),
      'l1u6_019': (195, 'تَنْتَظِرُ', 'اِنْتَظَرَ'),
    };
    final unit = catalog.topic(1, 7);
    expect(unit.length, greaterThanOrEqualTo(59));
    expect(catalog.coveredPositions(1, 7), 42);
    for (final entry in expected.entries) {
      final card = unit.singleWhere((w) => w.id == entry.key);
      final ref = card.bookReferences.singleWhere(
        (r) =>
            r['book'] == 1 &&
            r['chapter'] == 7 &&
            r['source_type'] == 'print_textbook_lesson_word',
      );
      final pdf = entry.value.$1;
      expect(card.arabic, entry.value.$3);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_lesson_page'], pdf - 22);
      expect(ref['printed_exercise_number'], pdf == 194 ? 1 : 4);
      expect(ref['printed_lesson_label'], entry.value.$2);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
    }
  });
}
