import 'dart:convert';
import 'dart:io';

import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Unit 16 glossary references keep the stable card IDs and the verified lesson pages',
    () {
      final manifest =
          jsonDecode(
                File('assets/data/corpus_manifest.json').readAsStringSync(),
              )
              as Map<String, dynamic>;
      final words = decodeAndMergeCorpora(
        (manifest['files'] as List<dynamic>)
            .cast<String>()
            .map((path) => File(path).readAsStringSync())
            .toList(),
      );
      final unit = filterWordsByChapter(words, 3, 16);
      final linkedPositions = unit
          .expand((word) => word.bookReferences)
          .where(
            (ref) =>
                ref['book'] == 3 &&
                ref['chapter'] == 16 &&
                ref['source_type'] == 'print_textbook_index_position',
          )
          .map((ref) => ref['printed_glossary_position'])
          .toList();
      expect(
        linkedPositions,
        unorderedEquals(List<int>.generate(65, (i) => i + 1)),
      );
      final wrap = unit.singleWhere(
        (w) => w.id == 'editorial_textiles_20261025_057',
      );
      final wrapRef = wrap.bookReferences.singleWhere(
        (r) =>
            r['book'] == 3 &&
            r['chapter'] == 16 &&
            r['printed_glossary_position'] == 52,
      );
      expect(wrapRef['pdf_glossary_page'], 201);
      expect(wrapRef['pdf_lesson_page'], 168);
      expect(wrapRef['printed_headword'], 'لَفَّ / يَلِفُّ');
      expect(
        wrap.grammar.join(' '),
        allOf(contains('يَلُفُّ'), contains('يَلِفُّ')),
      );
      for (final (id, pos) in const [
        ('bayna_scan_v1_226', 5),
        ('bayna_print46_20261207_005', 6),
        ('bayna_textbook_v3u16_027', 27),
        ('bayna_textbook_v3u16_041', 41),
        ('bayna_textbook_v3u16_048', 48),
        ('bayna_textbook_v3u16_059', 59),
        ('bayna_textbook_v3u16_062', 62),
      ]) {
        final card = unit.singleWhere((w) => w.id == id);
        final ref = card.bookReferences.singleWhere(
          (r) =>
              r['book'] == 3 &&
              r['chapter'] == 16 &&
              r['printed_glossary_position'] == pos,
        );
        expect(ref['pdf_glossary_page'], 201);
        expect(ref['pdf_lesson_page'], isNull);
        expect(card.grammar, isNotEmpty);
        if (id == 'bayna_textbook_v3u16_041') {
          expect(card.examples, hasLength(4));
          expect(
            card.examples.first,
            'يُرَفْرِفُ الْعَلَمُ فَوْقَ مَقَرِّ الْحُكُومَةِ.',
          );
        } else if (id == 'bayna_textbook_v3u16_048') {
          expect(card.examples, hasLength(3));
          expect(card.examples.first, contains('الْكَأْسَ'));
          expect(card.examples[1], contains('الطِّفْلُ'));
          expect(card.examples.last, contains('عَنِ الْأَذَى'));
        } else if (id == 'bayna_textbook_v3u16_062') {
          expect(card.examples, [
            'يَسَعُ الْإِنَاءُ لِتْرًا مِنَ الْمَاءِ.',
            'لَا يَسَعُكَ أَنْ تَتَجَاوَزَ هَذَا الْحَدَّ.',
            'وَسِعَ الْمَكَانُ جَمِيعَ الْحَاضِرِينَ.',
            'وَسِعَ كُرْسِيُّهُ السَّمَاوَاتِ وَالْأَرْضَ.',
          ]);
        } else {
          expect(card.examples, hasLength(2));
        }
      }
      expect(words.any((word) => word.id == 'l1u2_033'), isTrue);
      for (final (id, pos) in const [
        ('l3u08_007', 1),
        ('level1_topic1_042', 2),
        ('editorial_verbs_learning_20261025_076', 3),
        ('bayna_scan_v1_186', 4),
        ('bayna_scan_v1_345', 7),
        ('bayna_scan_v1_365', 8),
        ('bayna_scan_v1_428', 9),
        ('bayna_textbook_v3u16_010', 10),
        ('bayna_print56_20261207_009', 11),
        ('bayna_print31_20261206_011', 12),
        ('bayna_print31_20261206_005', 13),
        ('bayna_print57_20261207_005', 14),
        ('editorial_daily_travel_20261025_062', 15),
        ('bayna_print59_20261207_012', 16),
        ('bayna_textbook_v3u16_017', 17),
        ('bayna_textbook_v3u16_018', 18),
        ('l2u01_017', 19),
        ('bayna_textbook_v3u16_020', 20),
        ('bayna_textbook_v3u16_021', 21),
        ('l4u14_011', 22),
        ('bayna_textbook_v3u16_023', 23),
        ('bayna_textbook_v3u16_024', 24),
        ('bayna_textbook_v3u16_025', 25),
        ('bayna_textbook_v3u16_026', 26),
        ('bayna_textbook_v3u16_028', 28),
        ('bayna_textbook_v3u16_029', 29),
        ('bayna_textbook_v3u16_030', 30),
        ('bayna_textbook_v3u16_031', 31),
        ('bayna_textbook_v3u16_032', 32),
        ('bayna_textbook_v3u16_033', 33),
        ('bayna_textbook_v3u16_034', 34),
        ('bayna_textbook_v3u16_035', 35),
        ('bayna_textbook_v3u16_036', 36),
        ('editorial_daily_food_20261025_033', 37),
        ('editorial_verbs_home_20261025_022', 38),
        ('bayna_textbook_v3u16_039', 39),
        ('bayna_textbook_v3u16_040', 40),
        ('bayna_textbook_v3u16_042', 42),
        ('bayna_textbook_v3u16_043', 43),
        ('bayna_textbook_v3u16_044', 44),
        ('bayna_textbook_v3u16_045', 45),
        ('bayna_textbook_v3u16_046', 46),
        ('bayna_textbook_v3u16_047', 47),
        ('bayna_textbook_v3u16_049', 49),
        ('bayna_textbook_v3u16_050', 50),
        ('bayna_textbook_v3u16_051', 51),
        ('bayna_textbook_v3u16_053', 53),
        ('bayna_textbook_v3u16_054', 54),
        ('bayna_textbook_v3u16_055', 55),
        ('bayna_textbook_v3u16_056', 56),
        ('bayna_textbook_v3u16_057', 57),
        ('bayna_textbook_v3u16_058', 58),
        ('bayna_textbook_v3u16_060', 60),
        ('bayna_textbook_v3u16_061', 61),
        ('bayna_textbook_v3u16_063', 63),
        ('bayna_textbook_v3u16_064', 64),
        ('l3u02_004', 65),
      ]) {
        final word = unit.singleWhere((w) => w.id == id);
        final ref = word.bookReferences.singleWhere(
          (r) =>
              r['book'] == 3 &&
              r['chapter'] == 16 &&
              r['source_type'] == 'print_textbook_index_position',
        );
        expect(ref['printed_glossary_position'], pos);
        expect(ref['pdf_glossary_page'], 201);
        expect(
          ref['pdf_lesson_page'],
          pos == 45
              ? 172
              : pos == 64
              ? 180
              : [
                  7,
                  8,
                  10,
                  11,
                  14,
                  17,
                  20,
                  32,
                  33,
                  35,
                  39,
                  40,
                  42,
                  43,
                  50,
                  51,
                  55,
                  56,
                  61,
                  63,
                  65,
                ].contains(pos)
              ? 168
              : 169,
        );
        if (pos == 65) {
          expect(word.isInChapter(3, 2), isTrue);
          expect(word.meaning, contains('سِجِلٌّ'));
        }
        if (pos == 1) expect(word.isInChapter(3, 8), isTrue);
        if (pos == 2) expect(word.isInChapter(1, 1), isTrue);
        if (pos == 3) expect(word.meaning, contains('عَمَلٍ'));
        if (pos == 10) expect(word.additionalMeanings, isNotEmpty);
        if (pos == 19) expect(word.isInChapter(2, 1), isTrue);
        if (pos == 37) {
          expect(word.meaning, contains('الطَّعَامِ'));
          expect(word.additionalMeanings, contains(contains('النَّبَاتِ')));
        }
        if (pos == 22) {
          expect(word.isInChapter(4, 14), isTrue);
          expect(word.meaning, contains('الْمَشَارِيعَ'));
          expect(word.additionalMeanings, contains(contains('الطِّفْلَ')));
        }
      }
    },
  );
}
