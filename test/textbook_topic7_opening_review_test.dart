import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Study links explicit opening and lesson 58 words without duplicates',
    () {
      final manifest =
          jsonDecode(
                File('assets/data/corpus_manifest.json').readAsStringSync(),
              )
              as Map<String, dynamic>;
      final catalog = TextbookCatalog(
        decodeAndMergeCorpora(
          (manifest['files'] as List<dynamic>)
              .cast<String>()
              .map((path) => File(path).readAsStringSync())
              .toList(),
        ),
      );
      final topic = catalog.topic(1, 7);
      expect(topic.length, greaterThanOrEqualTo(104));
      expect(catalog.coveredPositions(1, 7), 42);
      for (final (id, pdf, label) in [
        ('l1u3_052', 186, 'الْجُمُعَةِ'),
        ('bayna_textbook_v1u1_013', 186, 'ثَلَاثَةُ'),
        ('bayna_textbook_v1u1_016', 186, 'خَمْسَةُ'),
        ('l1u6_022', 192, 'الظُّهْرُ'),
        ('l1u8_014', 192, 'مُمَرِّضَةٌ'),
        ('l1u4_001', 192, 'صَلَاةٌ'),
      ]) {
        final card = topic.singleWhere((w) => w.id == id);
        final ref = card.bookReferences.singleWhere(
          (r) => r['book'] == 1 && r['chapter'] == 7,
        );
        expect(ref['pdf_lesson_page'], pdf);
        expect(ref['printed_lesson_label'], label);
        expect(ref.containsKey('printed_glossary_position'), isFalse);
      }
      expect(topic.any((w) => w.id == 'l1u5_010'), isFalse);
    },
  );
}
