import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Fourth-level unit 2 keeps existing headwords and their official positions',
    () {
      final manifest = jsonDecode(
        File('assets/data/corpus_manifest.json').readAsStringSync(),
      );
      final all = decodeAndMergeCorpora(
        (manifest['files'] as List)
            .map((p) => File(p as String).readAsStringSync())
            .toList(),
      );
      final unit = filterWordsByChapter(all, 4, 2);
      for (final (id, pos, exact) in const [
        ('bayna_print01_restored_20261118_003', 1, 'إِبَاحَة'),
        ('bayna_print39_20261207_003', 2, 'ابْتَغَى'),
        ('bayna_print01_restored_20261118_011', 3, 'الْأَبْدَانُ'),
        ('bayna_textbook_v4u02_004', 4, 'أَبْكَار'),
        ('bayna_scan_v1_014', 5, 'الْإِبِلِ'),
        ('bayna_textbook_v4u02_006', 6, 'أَتْرَاب'),
        ('bayna_scan_v1_040', 7, 'أَجَازَ / تُجِيزُ'),
        ('l3u15_010', 8, 'الاجْتِهَادِ'),
        ('bayna_textbook_v4u02_009', 9, 'الْآخَرِينَ'),
        ('bayna_scan_v1_139', 10, 'الْأُخُوَّةِ'),
      ]) {
        final card = unit.singleWhere((w) => w.id == id);
        final ref = card.bookReferences.singleWhere(
          (r) =>
              r['source_type'] == 'print_textbook_index_position' &&
              r['book'] == 4 &&
              r['chapter'] == 2 &&
              r['printed_glossary_position'] == pos,
        );
        expect(ref['printed_headword'], exact);
        expect(ref['printed_glossary_page'], 200);
        expect(ref['pdf_glossary_page'], 218);
        expect(ref['printed_lesson_page'], 25);
        expect(ref['pdf_lesson_page'], 43);
      }
    },
  );
}
