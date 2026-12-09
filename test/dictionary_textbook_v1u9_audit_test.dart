import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Shopping index matches part 2 and keeps existing word identities', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 1, 9);
    bool isIndex(Map<String, dynamic> ref) =>
        ref['book'] == 1 &&
        ref['chapter'] == 9 &&
        ref['part'] == 2 &&
        ref['source_type'] == 'print_textbook_index_position';
    final refs = unit.expand((word) => word.bookReferences).where(isIndex);
    expect(
      refs.map((ref) => ref['printed_glossary_position']),
      unorderedEquals(List.generate(38, (i) => i + 1)),
    );
    for (final (id, pos, ix, pdf) in const [
      ('l1u9_027', 1, 27, 28),
      ('bayna_scan_v1_036', 2, 37, 29),
      ('l1u9_031', 3, 31, 28),
      ('l1u9_032', 4, 32, 31),
      ('l1u9_030', 5, 30, 28),
      ('l1u9_028', 6, 28, 28),
      ('l1u3_037', 7, 38, 28),
      ('l1u9_029', 8, 29, 28),
      ('l1u9_025', 9, 25, 26),
      ('bayna_textbook_v1u9_010', 10, 39, 28),
      ('l1u9_020', 11, 20, 26),
      ('l1u9_021', 12, 21, 26),
      ('bayna_textbook_v1u9_013', 13, 40, 24),
      ('bayna_textbook_v1u9_014', 14, 41, 26),
      ('l1u9_012', 15, 12, 28),
      ('bayna_textbook_v1u9_016', 16, 42, 28),
      ('l1u9_024', 17, 24, 26),
      ('l1u9_003', 18, 3, 24),
      ('l1u9_009', 19, 9, 26),
      ('l1u9_005', 20, 5, 24),
      ('l1u9_022', 21, 22, 26),
      ('bayna_textbook_v1u9_022', 22, 43, 26),
      ('l1u9_026', 23, 26, 26),
      ('bayna_textbook_v1u9_024', 24, 44, 26),
      ('l1u9_011', 25, 11, 28),
      ('bayna_textbook_v1u9_026', 26, 48, 0),
      ('l1u9_010', 27, 45, 28),
      ('l1u9_010', 28, 10, 28),
      ('bayna_textbook_v1u9_029', 29, 46, 24),
      ('bayna_textbook_v1u9_030', 30, 47, 24),
      ('bayna_textbook_v1u9_031', 31, 49, 28),
      ('bayna_print57_20261207_002', 32, 50, 26),
      ('bayna_textbook_v1u9_033', 33, 51, 26),
      ('ind_adjective_context_20261025_110', 34, 52, 24),
      ('l1u9_001', 35, 1, 24),
      ('bayna_textbook_v1u9_036', 36, 53, 24),
      ('l1u9_023', 37, 23, 34),
      ('bayna_textbook_v1u9_038', 38, 54, 28),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) => isIndex(ref) && ref['printed_glossary_position'] == pos,
      );
      expect(ref['index'], ix);
      expect(ref['printed_glossary_page'], 475);
      expect(ref['pdf_glossary_page'], 259);
      if (pos == 26) {
        expect(ref.containsKey('printed_lesson_page'), isFalse);
        expect(ref.containsKey('pdf_lesson_page'), isFalse);
        expect(ref['context_status'], 'printed_grammar_label_only');
        expect(word.arabic, 'لَمْ');
      } else {
        expect(ref['printed_lesson_page'], pdf + 216);
        expect(ref['pdf_lesson_page'], pdf);
      }
      if (pos == 30) {
        expect(ref['printed_headword'], 'كِتَابُ قَوَاعِدِ');
      }
      if (pos == 34) {
        expect(word.additionalMeanings, anyElement(contains('دَفْعُهُ')));
        expect(word.meaning, contains('تَقْدِيمُهُ'));
      }
      if (pos == 38) {
        expect(word.antonyms, contains('هُنَاكَ'));
      }
      if (pos == 27) {
        expect(ref['printed_headword'], 'قُمْصَانٌ');
        expect(word.arabic, 'قَمِيصٌ');
      }
      if (pos == 30) {
        expect(word.arabic, 'كِتَابُ قَوَاعِدَ');
        expect(word.examples, anyElement(contains('الْقَوَاعِدِ')));
      }
      if (pos == 2) {
        expect(word.arabic, 'أَثْوَابٌ');
        expect(word.additionalMeanings, anyElement(contains('طَوِيلَةٌ')));
      }
      if (pos == 7) {
        expect(
          filterWordsByChapter(words, 1, 3).any((w) => w.id == id),
          isTrue,
        );
      }
      if (pos == 10) {
        expect(word.arabic, 'بِكَمْ');
        expect(word.examples, hasLength(2));
      }
    }
  });
}
