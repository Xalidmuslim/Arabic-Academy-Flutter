import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index4(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 1 &&
    ref['chapter'] == 4 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 4 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 4);
    final refs = unit.expand((word) => word.bookReferences).where(index4);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(8, (i) => i + 1)));
    expect(unit.length, 40);
    for (final (id, pos, pdf, headword) in [
      ('bayna_scan_v1_009', 1, 88, 'أَبَى / يَأْبَى'),
      ('l3u04_022', 2, 88, 'اتِّبَاعٌ'),
      ('editorial_verbs_learning_20261025_089', 3, 89, 'أَتْقَنَ / يُتْقِنُ'),
      ('bayna_scan_v1_059', 4, 88, 'أَجْمَعَ / يُجْمِعُ'),
      ('bayna_print52_20261207_011', 5, 89, 'اغْتَنَمَ / يَغْتَنِمُ'),
      ('bayna_scan_v1_519', 6, 88, 'أَفْعَالٌ'),
      ('bayna_scan_v1_568', 7, 88, 'أَقْوَالٌ'),
      ('l3u15_029', 8, 89, 'أَوْصَى / يُوصِي'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index4(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 173);
      expect(ref['pdf_glossary_page'], 200);
      expect(ref['printed_lesson_page'], pdf - 26);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index4)).length, 8);
  });
}
