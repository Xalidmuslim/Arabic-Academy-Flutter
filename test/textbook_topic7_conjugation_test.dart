import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Study keeps one card for each illustrated conjugation series', () {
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
    const forms = <String, (String, String, String)>{
      'l1u4_017': ('غَسَلَ', 'يَغْسِلُ', 'اِغْسِلْ'),
      'l1u5_031': ('شَرِبَ', 'يَشْرَبُ', 'اِشْرَبْ'),
      'demo31': ('قَرَأَ', 'يَقْرَأُ', 'اِقْرَأْ'),
      'l1u4_016': ('كَنَسَ', 'يَكْنُسُ', 'اُكْنُسْ'),
      'l1u3_033': ('شَاهَدَ', 'يُشَاهِدُ', 'شَاهِدْ'),
      'level1_topic1_037': ('سَمِعَ', 'يَسْمَعُ', 'اِسْمَعْ'),
      'demo30': ('كَتَبَ', 'يَكْتُبُ', 'اُكْتُبْ'),
    };
    final unit = catalog.topic(1, 7);
    expect(unit.length, greaterThanOrEqualTo(65));
    expect(catalog.coveredPositions(1, 7), 42);
    for (final entry in forms.entries) {
      final card = unit.singleWhere((w) => w.id == entry.key);
      final ref = card.bookReferences.singleWhere(
        (r) => r['book'] == 1 && r['chapter'] == 7,
      );
      expect(card.arabic, entry.value.$1);
      expect(ref['lesson59_conjugation_pdf_page'], 196);
      expect(ref['lesson59_conjugation_printed_page'], 174);
      expect(ref['lesson59_past'], entry.value.$1);
      expect(ref['lesson59_present'], entry.value.$2);
      expect(ref['lesson59_imperative'], entry.value.$3);
      if (card.id == 'demo30') {
        expect(ref['printed_glossary_position'], 29);
      } else {
        expect(ref['printed_glossary_position'], isNull);
        expect(ref['source_type'], 'print_textbook_lesson_word');
      }
    }
  });
}
