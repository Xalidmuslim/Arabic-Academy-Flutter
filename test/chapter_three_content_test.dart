import 'dart:convert';
import 'dart:io';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Housing unit retains 52 independently ordered Arabic entries', () async {
    final source = jsonDecode(await File('assets/data/entries.json').readAsString())
        as Map<String, dynamic>;
    final entries = (source['entries'] as List<dynamic>)
        .cast<Map<String, dynamic>>();
    final positions = <int, Map<String, dynamic>>{};
    for (final entry in entries) {
      final refs = (entry['book_references'] as List<dynamic>?) ??
          (entry['book_reference'] == null
              ? <dynamic>[] : <dynamic>[entry['book_reference']]);
      for (final raw in refs) {
        final ref = raw as Map<String, dynamic>;
        if (ref['book'] != 1 || ref['chapter'] != 3) continue;
        // The 52 historical positions are distinct from later lesson witnesses.
        if (ref['source_type'] == 'print_textbook_lesson_word') {
          const lessons = {'l1u2_026': 62, 'l1u6_031': 65, 'l1u6_032': 65, 'l1u3_044': 67};
          expect(lessons.containsKey(entry['id']), isTrue);
          expect(ref['printed_lesson_page'], lessons[entry['id']]);
          expect(ref.containsKey('printed_glossary_position'), isFalse);
          continue;
        }
        final index = ref['index'] as int;
        const addedLinks = {
          'l1u9_015': (9, 54),
          'demo3': (10, 55),
          'l1u5_035': (11, 56),
          'l1u2_027': (35, 60),
          'l1u5_037': (41, 64),
          'l1u4_030': (44, 66),
          'l1u4_029': (45, 67),
          'l1u9_016': (49, 70),
        };
        final newLink = addedLinks[entry['id']];
        if (newLink != null) {
          expect(ref['source_type'], 'print_textbook_index_position');
          expect(ref['printed_glossary_position'], newLink.$1);
          expect(index, newLink.$2);
          continue;
        }
        expect(positions.containsKey(index), isFalse,
          reason: 'Repeated third-unit position $index');
        expect(ref['official_end_glossary_checked'], isFalse);
        const verified = {
          'l1u3_012': 1,
          'l1u3_048': 2,
          'l1u3_047': 3,
          'l1u3_023': 4,
          'l1u3_032': 5,
          'l1u3_050': 6,
          'l1u3_015': 7,
          'demo1': 12,
          'l1u3_035': 13,
          'l1u3_049': 14,
          'l1u3_019': 15,
          'demo5': 16,
          'l1u3_052': 17,
          'l1u3_008': 18,
          'l1u3_001': 19,
          'l1u3_051': 22,
          'demo28': 23,
          'l1u3_010': 24,
          'level1_topic1_028': 25,
          'l1u3_046': 26,
          'l1u3_014': 27,
          'l1u3_016': 28,
          'l1u3_020': 29,
          'l1u3_013': 30,
          'l1u3_029': 31,
          'l1u3_005': 32,
          'l1u3_022': 34,
          'l1u3_018': 38,
          'l1u3_043': 40,
          'l1u3_045': 42,
          'l1u3_021': 46,
          'l1u3_002': 50,
          'demo_new2': 51,
        };
        if (verified.containsKey(entry['id'])) {
          expect(ref['source_type'], 'print_textbook_index_position');
          expect(ref['printed_glossary_position'], verified[entry['id']]);
          expect(ref['source_url'],
              'https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page=257');
          final earlier = entry['book_reference'] as Map<String, dynamic>;
          if (entry['id'] == 'level1_topic1_028') {
            expect(earlier['chapter'], 1);
            expect(earlier['index'], 28);
            expect(entry['sources'], contains('https://www.isalkini.com/6840/'));
          } else {
            expect(earlier['index'], index);
            expect(earlier['source_url'], 'https://www.isalkini.com/6840/');
          }
        } else {
          expect(ref['source_url'], 'https://www.isalkini.com/6840/');
        }
        positions[index] = entry;
        for (final key in [
          'synonyms', 'antonyms', 'grammar', 'collocations',
          'examples_ar', 'additional_meanings_ar'
        ]) {
          expect(entry[key], isA<List<dynamic>>());
        }
        expect((entry['meaning_ar'] as String).isNotEmpty, isTrue);
        expect((entry['grammar'] as List).isNotEmpty, isTrue);
        expect((entry['examples_ar'] as List).isNotEmpty, isTrue);
        final lexical = [
          entry['arabic'], entry['meaning_ar'], entry['usage_note_ar'],
          ...(entry['synonyms'] as List<dynamic>),
          ...(entry['antonyms'] as List<dynamic>),
          ...(entry['grammar'] as List<dynamic>),
          ...(entry['collocations'] as List<dynamic>),
          ...(entry['examples_ar'] as List<dynamic>)
        ].join(' ');
        expect(RegExp(r'[А-Яа-яЁё]').hasMatch(lexical), isFalse);
      }
    }
    expect(positions.length, 52);
    expect(positions.keys.toList()..sort(), List<int>.generate(52, (i) => i + 1));
    // JSON is NFC-normalized: the dammatan precedes shadda in Unicode order.
    // The conventional displayed spelling remains exactly the same.
    expect(positions[1]!['arabic'], 'حَيٌّ');
    expect(positions[5]!['arabic'], 'شَقَّةٌ');
    expect(positions[12]!['arabic'], 'أَثَاثٌ');
  });

  test('Shared housing word is linked without duplication', () async {
    final data = jsonDecode(await File('assets/data/entries.json').readAsString())
        as Map<String, dynamic>;
    final entries = (data['entries'] as List<dynamic>)
        .cast<Map<String, dynamic>>();
    final house = entries.where((e) => e['arabic'] == 'بَيْتٌ').toList();
    expect(house.length, 1);
    final refs = (house.single['book_references'] as List<dynamic>)
        .cast<Map<String, dynamic>>();
    expect(refs.any((r) => r['chapter'] == 3), isTrue);
  });
}
