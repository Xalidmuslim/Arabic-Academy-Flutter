import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Study includes separately illustrated occupations from lesson 59', () {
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
    const expected = <String, (String, String)>{
      'demo6': ('مُدَرِّسٌ', 'مُدَرِّسَةٌ'),
      'demo4': ('مُدَرِّسَةٌ', 'مُدَرِّسٌ'),
      'l1u2_007': ('مُعَلِّمَةٌ', 'مُعَلِّمٌ'),
      'level1_topic1_016': ('مُهَنْدِسٌ', 'مُهَنْدِسَةٌ'),
      'bayna_textbook_v1u1_lesson_102': ('مُهَنْدِسَةٌ', 'مُهَنْدِسٌ'),
      'demo7': ('طَالِبٌ', 'طَالِبَةٌ'),
      'bayna_textbook_v1u1_020': ('طَالِبَةٌ', 'طَالِبٌ'),
      'demo_new0': ('طَبِيبٌ', 'طَبِيبَةٌ'),
      'bayna_textbook_v1u1_021': ('طَبِيبَةٌ', 'طَبِيبٌ'),
    };
    final unit = catalog.topic(1, 7);
    expect(unit.length, greaterThanOrEqualTo(50));
    expect(catalog.coveredPositions(1, 7), 42);
    for (final entry in expected.entries) {
      final card = unit.singleWhere((w) => w.id == entry.key);
      final ref = card.bookReferences.singleWhere(
        (r) =>
            r['book'] == 1 &&
            r['chapter'] == 7 &&
            r['verified_textbook_witness_type'] ==
                'illustrated_profession_label',
      );
      expect(card.arabic, entry.value.$1);
      expect(ref['source_type'], 'print_textbook_lesson_word');
      expect(ref['pdf_lesson_page'], 194);
      expect(ref['printed_lesson_page'], 172);
      expect(ref['printed_exercise_number'], 2);
      expect(ref['printed_lesson_label'], entry.value.$1);
      expect(ref['printed_paired_lesson_label'], entry.value.$2);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
    }
    final teacher = unit.singleWhere((w) => w.id == 'l1u2_006');
    final existing = teacher.bookReferences.singleWhere(
      (r) => r['book'] == 1 && r['chapter'] == 7,
    );
    expect(existing['printed_glossary_position'], 37);
    expect(existing['illustrated_pair_pdf_page'], 194);
  });
}
