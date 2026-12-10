import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index12(Map<String, dynamic> ref) =>
    ref['book'] == 2 &&
    ref['part'] == 2 &&
    ref['chapter'] == 12 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 2 unit 12 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 2, 12);
    final refs = unit.expand((word) => word.bookReferences).where(index12);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(9, (i) => i + 1)));
    expect(unit.length, 40);
    for (final (id, pos, pdf, headword) in [
      ('bayna_scan_v1_061', 1, 109, 'أَجْنَبِيَّة'),
      ('editorial_verbs_social_20261025_034', 2, 96, 'اِحْتَرَمَ / يَحْتَرِمُ'),
      ('bayna_scan_v1_116', 3, 96, 'أَخْبَرَ / يُخْبِرُ'),
      ('l4draft07_032', 4, 109, 'اِسْتِعْمال'),
      ('l2u09_015', 5, 109, 'إِعْلام'),
      ('bayna_scan_v1_487', 6, 101, 'أَغْلَى'),
      ('bayna_textbook_v2u12_007', 7, 101, 'أَكْثَر'),
      ('bayna_print57_20261207_013', 8, 109, 'اِنْتِشار'),
      ('bayna_print33_20261206_016', 9, 101, 'أَنْصار'),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) => index12(ref) && ref['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 434);
      expect(ref['pdf_glossary_page'], 228);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_lesson_page'], pdf + 206);
      expect(ref['printed_headword'], headword);
    }
    final verb = words.singleWhere((w) => w.id == 'bayna_scan_20261114_001');
    expect(verb.bookReferences.any(index12), isFalse);
    expect(unit.where((word) => word.bookReferences.any(index12)).length, 9);
  });
}
