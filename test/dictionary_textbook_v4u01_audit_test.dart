import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Fourth-level unit 1 cards preserve ID and distinguish printed and PDF pages',
    () {
      final manifest =
          jsonDecode(
                File('assets/data/corpus_manifest.json').readAsStringSync(),
              )
              as Map<String, dynamic>;
      final all = decodeAndMergeCorpora(
        (manifest['files'] as List)
            .map((p) => File(p as String).readAsStringSync())
            .toList(),
      );
      final unit = filterWordsByChapter(all, 4, 1);
      for (final (id, pos, word) in const [
        ('bayna_scan_v1_058', 1, 'إِجْمَاعٌ'),
        ('bayna_textbook_v4u01_002', 2, 'آدَمُ'),
        ('bayna_print44_20261207_003', 3, 'اِزْدِيَادٌ'),
        ('bayna_print48_20261207_010', 4, 'اِسْتَنْشَقَ'),
      ]) {
        final card = unit.singleWhere((w) => w.id == id);
        expect(card.arabic, word);
        final ref = card.bookReferences.singleWhere(
          (r) =>
              r['book'] == 4 &&
              r['chapter'] == 1 &&
              r['printed_glossary_position'] == pos,
        );
        expect(ref['printed_glossary_page'], 200);
        expect(ref['pdf_glossary_page'], 218);
        expect(ref['printed_lesson_page'], 3);
        expect(ref['pdf_lesson_page'], 21);
      }
    },
  );
}
