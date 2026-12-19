import 'dart:convert';
import 'dart:io';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Family chapter retains 36 original entries and their source history', () async {
    final db = jsonDecode(await File('assets/data/entries.json').readAsString())
        as Map<String, dynamic>;
    final rows = (db['entries'] as List<dynamic>).cast<Map<String, dynamic>>();
    final grouped = <int, Map<String, dynamic>>{};
    for (final entry in rows) {
      final refs = (entry['book_references'] as List<dynamic>?) ??
          (entry['book_reference'] == null
            ? <dynamic>[] : <dynamic>[entry['book_reference']]);
      for (final raw in refs) {
        final ref = raw as Map<String, dynamic>;
        if (ref['book'] != 1 || ref['chapter'] != 2) continue;
        if (ref['source_type'] == 'print_textbook_lesson_word') continue;
        final index = ref['index'] as int;
        if (entry['id'] == 'l1u6_021' || entry['id'] == 'l1u7_029') {
          final isDawn = entry['id'] == 'l1u6_021';
          expect(index, isDawn ? 50 : 51);
          expect(ref['source_type'], 'print_textbook_index_position');
          expect(ref['printed_glossary_position'], isDawn ? 29 : 30);
          expect((entry['book_reference'] as Map)['chapter'], isDawn ? 6 : 7);
          continue;
        }
        if (entry['id'] == 'l1u4_027' || entry['id'] == 'l1u4_031') {
          final isQuestion = entry['id'] == 'l1u4_027';
          expect(index, isQuestion ? 54 : 58);
          expect(ref['source_type'], 'print_textbook_index_position');
          expect(ref['printed_glossary_position'], isQuestion ? 38 : 45);
          expect((entry['book_reference'] as Map)['chapter'], 4);
          continue;
        }
        if (entry['id'] == 'demo7') {
          expect(index, 48);
          expect(ref['source_type'], 'print_textbook_index_position');
          expect(ref['printed_glossary_position'], 24);
          expect((entry['book_reference'] as Map)['chapter'], 1);
          continue;
        }
        if (entry['id'] == 'l1u4_033') {
          expect(index, 39);
          expect(ref['source_type'], 'print_textbook_index_position');
          expect(ref['printed_glossary_position'], 7);
          expect((entry['book_reference'] as Map)['chapter'], 4);
          continue;
        }
        expect(grouped.containsKey(index), false, reason: 'Duplicate index $index');
        grouped[index] = entry;
        expect(ref['official_end_glossary_checked'], false);
        const verified = {
          'demo13': 1,
          'l1u2_016': 2,
          'l1u2_025': 4,
          'demo12': 5,
          'demo14': 8,
          'l1u2_034': 12,
          'l1u2_008': 14,
          'l1u2_009': 15,
          'l1u2_026': 16,
          'l1u2_023': 20,
          'l1u2_036': 21,
          'level1_topic1_023': 23,
          'l1u2_012': 26,
          'l1u2_013': 27,
          'l1u2_027': 28,
          'demo31': 31,
          'l1u2_031': 34,
          'l1u2_028': 35,
          'l1u2_029': 36,
          'l1u2_007': 37,
          'l1u2_030': 39,
          'l1u2_003': 43,
          'l1u2_004': 44,
        };
        if (verified.containsKey(entry['id'])) {
          expect(ref['source_type'], 'print_textbook_index_position');
          expect(ref['printed_glossary_position'], verified[entry['id']]);
          expect(ref['source_url'],
              'https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page=257');
          final earlier = entry['book_reference'] as Map<String, dynamic>;
          if (entry['id'] == 'level1_topic1_023') {
            expect(earlier['chapter'], 1);
            expect(earlier['index'], 23);
            expect(entry['sources'], contains('https://www.isalkini.com/6837/'));
          } else if (entry['id'] == 'demo31') {
            expect(earlier['chapter'], 1);
            expect(earlier['index'], 43);
            expect(entry['sources'], contains('https://www.isalkini.com/6837/'));
          } else {
            expect(earlier['index'], index);
            expect(earlier['source_url'], 'https://www.isalkini.com/6837/');
          }
        } else {
          expect(ref['source_url'], 'https://www.isalkini.com/6837/');
        }
      }
    }
    expect(grouped.length, 36);
    expect(grouped.keys.toList()..sort(), List.generate(36, (i) => i + 1));
    for (final entry in grouped.values) {
      expect((entry['meaning_ar'] as String).isNotEmpty, isTrue);
      expect(RegExp(r'[А-Яа-яЁё]').hasMatch(entry['meaning_ar'] as String), isFalse);
      for (final key in ['synonyms', 'antonyms', 'grammar',
                         'collocations', 'examples_ar', 'additional_meanings_ar']) {
        expect(entry[key], isA<List<dynamic>>());
      }
      expect((entry['grammar'] as List).isNotEmpty, isTrue);
      expect((entry['examples_ar'] as List).isNotEmpty, isTrue);
    }
    expect((grouped[24]!['arabic'] as String), 'وَلَدٌ');
    expect((grouped[33]!['arabic'] as String), 'وَلَدَ');
  });

  test('Shared first chapter words retain original provenance', () async {
    final root = jsonDecode(await File('assets/data/entries.json').readAsString())
        as Map<String, dynamic>;
    final entries = (root['entries'] as List<dynamic>).cast<Map<String, dynamic>>();
    final shared = entries.firstWhere((e) => e['arabic'] == 'صُورَةٌ');
    final refs = (shared['book_references'] as List<dynamic>)
        .cast<Map<String, dynamic>>();
    expect(refs.any((r) => r['chapter'] == 1), true);
    expect(refs.any((r) => r['chapter'] == 2), true);
  });
}
