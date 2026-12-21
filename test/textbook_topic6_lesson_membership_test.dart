import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Prayer preserves print coverage and distinct witnessed words', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final catalog = TextbookCatalog(words);
    final ids = catalog.topic(1, 6).map((w) => w.id).toList();
    expect(catalog.coveredPositions(1, 6), 37);
    expect(ids, hasLength(112));
    expect(ids.toSet(), hasLength(ids.length));
    expect(ids, containsAll(['l1u4_001', 'l1u6_021', 'l1u6_032']));
    const ordinals = [
      'bayna_print37_20261206_008',
      'bayna_textbook_v1u4_010',
      'bayna_textbook_v1u4_009',
      'bayna_textbook_v1u4_013',
      'bayna_textbook_v1u3_020',
      'bayna_textbook_v1u6_014',
      'bayna_textbook_v1u6_013',
      'bayna_textbook_v1u6_010',
      'bayna_textbook_v1u6_009',
      'bayna_textbook_v1u6_020',
    ];
    expect(ids, containsAll(ordinals));
    for (final (offset, id) in ordinals.indexed) {
      final word = words.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) =>
            ref['book'] == 1 &&
            ref['chapter'] == 6 &&
            ref['verified_textbook_witness_type'] ==
                'illustrated_ordinal_label',
      );
      expect(ref['pictured_number'], offset + 1);
      expect(ref['printed_lesson_page'], 143);
      expect(ref['pdf_lesson_page'], 165);
      expect(ref.containsKey('printed_glossary_position'), offset >= 5);
      expect(ref['printed_lesson_label'], isNotEmpty);
      expect(ref.containsKey('verified_lesson_phrase'), isFalse);
    }
    const pictureLabels = <String, String>{
      'l2u11_007': 'الْقُرْآنَ',
      'demo2': 'الْكِتَابَ',
      'l1u4_009': 'الصَّحِيفَةَ',
      'l1u5_012': 'الْفَاكِهَةَ',
      'l1u5_016': 'الشَّايَ',
      'l1u5_017': 'الْقَهْوَةَ',
      'l1u5_013': 'الْمَاءَ',
      'l1u2_030': 'النَّظَّارَةَ',
    };
    expect(ids, containsAll(pictureLabels.keys));
    expect(ids, isNot(contains('l3u14_001')));
    expect(ids, isNot(contains('bayna_print280_left_20261215_933')));
    for (final (offset, e) in pictureLabels.entries.indexed) {
      final word = words.singleWhere((w) => w.id == e.key);
      final ref = word.bookReferences.singleWhere(
        (ref) =>
            ref['book'] == 1 &&
            ref['chapter'] == 6 &&
            ref['verified_textbook_witness_type'] ==
                'illustrated_substitution_option',
      );
      expect(ref['index'], 60 + offset);
      expect(ref['printed_lesson_page'], 145);
      expect(ref['pdf_lesson_page'], 167);
      expect(ref['printed_exercise_number'], 3);
      expect(ref['printed_lesson_label'], e.value);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
      expect(ref.containsKey('verified_lesson_phrase'), isFalse);
    }
    const destinations = [
      'level1_topic1_056',
      'level1_topic1_055',
      'level1_topic1_057',
      'l1u2_031',
      'l1u4_002',
      'demo1',
      'l1u3_005',
      'l1u2_028',
    ];
    expect(ids, containsAll(destinations));
    expect(ids, isNot(contains('bayna_print321_left_tail_20261217_1310')));
    expect(ids, isNot(contains('demo4')));
    for (final (offset, id) in destinations.indexed) {
      final word = words.singleWhere((w) => w.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) =>
            ref['book'] == 1 &&
            ref['chapter'] == 6 &&
            ref['verified_textbook_witness_type'] ==
                'illustrated_destination_option',
      );
      expect(ref['index'], 68 + offset);
      expect(ref['printed_lesson_page'], offset < 3 ? 145 : 146);
      expect(ref['pdf_lesson_page'], offset < 3 ? 167 : 168);
      expect(ref['printed_exercise_number'], offset < 3 ? 2 : 4);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
      expect(ref.containsKey('verified_lesson_phrase'), isFalse);
    }
    const verbForms = <String, (String, String?)>{
      'l1u4_012': ('يَسْتَيْقِظُ', 'اِسْتَيْقِظْ'),
      'demo31': ('يَقْرَأُ', 'اِقْرَأْ'),
      'l1u4_016': ('يَكْنُسُ', 'اُكْنُسْ'),
      'l1u4_017': ('يَغْسِلُ', 'اِغْسِلْ'),
      'l1u5_025': ('يَأْكُلُ', 'كُلْ'),
      'l1u3_033': ('يُشَاهِدُ', 'شَاهِدْ'),
      'level1_topic1_033': ('يَسْتَمِعُ', 'اِسْتَمِعْ'),
      'l1u2_036': ('تُصَلِّي', null),
    };
    expect(ids, containsAll(verbForms.keys));
    for (final (offset, e) in verbForms.entries.indexed) {
      final word = words.singleWhere((w) => w.id == e.key);
      final ref = word.bookReferences.singleWhere(
        (ref) =>
            ref['book'] == 1 &&
            ref['chapter'] == 6 &&
            ref['verified_textbook_witness_type'] ==
                'verified_grammar_table_forms',
      );
      expect(ref['index'], 76 + offset);
      expect(ref['printed_lesson_page'], 147);
      expect(ref['pdf_lesson_page'], 169);
      expect(ref['printed_grammar_table_row'], offset < 7 ? 5 : 1);
      expect(ref['printed_present_form'], e.value.$1);
      expect(ref['printed_imperative_form'], e.value.$2);
      expect(ref['printed_exercise_number'], offset < 6 ? 5 : null);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
      expect(ref.containsKey('verified_lesson_phrase'), isFalse);
    }
    const linkedExercises = <String, (int, int, String)>{
      'l1u3_052': (169, 1, 'الْجُمُعَةَ'),
      'demo_new0': (169, 2, 'الطَّبِيبِ'),
      'l1u13_009': (176, 2, 'مُسَافِرٌ'),
      'l1u4_035': (168, 5, 'مُبَكِّرًا'),
      'l1u4_036': (177, 4, 'مُتَأَخِّرًا'),
      'level1_topic1_058': (173, 1, 'باكستان'),
      'l1u2_027': (174, 2, 'الْغُرْفَة'),
      'demo7': (176, 1, 'الطَّالِب'),
      'l1u2_026': (174, 3, 'الْحَمَّامِ'),
    };
    expect(ids, containsAll(linkedExercises.keys));
    expect(ids, isNot(contains('editorial_daily_travel_20261025_039')));
    expect(ids, isNot(contains('bayna_print123_20261213_017')));
    for (final (offset, e) in linkedExercises.entries.indexed) {
      final word = words.singleWhere((w) => w.id == e.key);
      final ref = word.bookReferences.singleWhere(
        (ref) =>
            ref['book'] == 1 &&
            ref['chapter'] == 6 &&
            ref['index'] == 84 + offset,
      );
      expect(ref['pdf_lesson_page'], e.value.$1);
      expect(ref['printed_lesson_page'], e.value.$1 - 22);
      expect(ref['printed_exercise_number'], e.value.$2);
      expect(ref['printed_lesson_label'], e.value.$3);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
      if (e.key == 'l1u13_009') {
        expect(ref['printed_alternate_form'], 'مُسَافِرَةٌ');
      }
    }
    const readingAudio = <String, (int, int, String)>{
      'l1u4_004': (178, 5, 'بِالْحَافِلَةِ'),
      'l1u4_003': (178, 5, 'بِالسَّيَّارَةِ'),
      'demo26': (176, 2, 'تَذْهَبُ'),
      'l1u3_029': (275, 4, 'يَسْكُنُ'),
      'l1u3_051': (178, 5, 'الْخَمِيسِ'),
      'l1u2_034': (174, 3, 'أَتَوَضَّأُ'),
    };
    expect(ids, containsAll(readingAudio.keys));
    for (final (offset, e) in readingAudio.entries.indexed) {
      final word = words.singleWhere((w) => w.id == e.key);
      final ref = word.bookReferences.singleWhere(
        (ref) =>
            ref['book'] == 1 &&
            ref['chapter'] == 6 &&
            ref['index'] == 93 + offset,
      );
      expect(ref['pdf_lesson_page'], e.value.$1);
      expect(ref['printed_lesson_page'], e.value.$1 - 22);
      expect(ref['printed_exercise_number'], e.value.$2);
      expect(ref['printed_lesson_label'], e.value.$3);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
      if (e.key == 'l1u3_029') {
        expect(ref['printed_listening_transcript'], isTrue);
      }
    }
    const nationalityTime = <String, (int, int, String)>{
      'level1_topic1_006': (178, 5, 'بَلَدٍ'),
      'level1_topic1_007': (178, 5, 'جِنْسِيَّتُهُ'),
      'ch1_59': (178, 5, 'تُرْكِيٌّ'),
      'ch1_61': (275, 3, 'سُورِيٌّ'),
      'l1u3_040': (178, 6, 'يَنَامُ'),
      'l1u3_045': (175, 5, 'لَدَيْكَ'),
    };
    expect(ids, containsAll(nationalityTime.keys));
    for (final (offset, e) in nationalityTime.entries.indexed) {
      final word = words.singleWhere((w) => w.id == e.key);
      final ref = word.bookReferences.singleWhere(
        (ref) =>
            ref['book'] == 1 &&
            ref['chapter'] == 6 &&
            ref['index'] == 99 + offset,
      );
      expect(ref['pdf_lesson_page'], e.value.$1);
      expect(ref['printed_lesson_page'], e.value.$1 - 22);
      expect(ref['printed_exercise_number'], e.value.$2);
      expect(ref['printed_lesson_label'], e.value.$3);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
      expect(ref['verified_lesson_phrase'], isNotEmpty);
      if (e.key == 'ch1_61') {
        expect(ref['printed_listening_transcript'], isTrue);
      }
    }
    const questionsAnswers = <String, (int, int, String)>{
      'l1u2_025': (174, 2, 'أَذَانُ'),
      'bayna_print38_20261206_014': (176, 2, 'أَيْنَ'),
      'l1u4_033': (176, 2, 'إِلَى'),
      'l1u4_029': (178, 5, 'مَاذَا'),
      'l1u4_024': (178, 5, 'مَتَى'),
      'l1u4_026': (178, 5, 'لِمَاذَا'),
      'l1u4_028': (177, 4, 'هَلْ'),
      'l1u5_037': (177, 4, 'لَا'),
      'bayna_textbook_v1u1_037': (177, 4, 'نَعَمْ'),
    };
    expect(ids, containsAll(questionsAnswers.keys));
    for (final (offset, e) in questionsAnswers.entries.indexed) {
      final word = words.singleWhere((w) => w.id == e.key);
      final ref = word.bookReferences.singleWhere(
        (ref) =>
            ref['book'] == 1 &&
            ref['chapter'] == 6 &&
            ref['index'] == 105 + offset,
      );
      expect(ref['pdf_lesson_page'], e.value.$1);
      expect(ref['printed_lesson_page'], e.value.$1 - 22);
      expect(ref['printed_exercise_number'], e.value.$2);
      expect(ref['printed_lesson_label'], e.value.$3);
      expect(ref['verified_lesson_phrase'], isNotEmpty);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
    }
    const transportAndPronouns = <String, (int, String)>{
      'l1u6_016': (161, 'يَرْكَبُ'),
      'l1u4_025': (160, 'كَيْفَ'),
      'l1u5_029': (161, 'سَيُسَافِرُ'),
      'level1_topic1_052': (167, 'أَنْتَ'),
      'bayna_print32_20261206_013': (167, 'أَنْتِ'),
      'level1_topic1_050': (167, 'هُوَ'),
      'level1_topic1_051': (167, 'هِيَ'),
      'bayna_print32_20261206_003': (168, 'أَنَا'),
      'l1u4_027': (161, 'مَنْ'),
      'l1u4_030': (159, 'مَا'),
    };
    expect(ids, containsAll(transportAndPronouns.keys));
    for (final (offset, e) in transportAndPronouns.entries.indexed) {
      final word = words.singleWhere((w) => w.id == e.key);
      final ref = word.bookReferences.singleWhere(
        (r) =>
            r['book'] == 1 && r['chapter'] == 6 && r['index'] == 114 + offset,
      );
      expect(ref['pdf_lesson_page'], e.value.$1);
      expect(ref['printed_lesson_page'], e.value.$1 - 22);
      expect(ref['printed_lesson_label'], e.value.$2);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
      if (const [
        'bayna_print32_20261206_013',
        'level1_topic1_050',
        'level1_topic1_051',
      ].contains(e.key)) {
        expect(ref.containsKey('verified_lesson_phrase'), isFalse);
        expect(ref['verified_prompt_label'], isNotEmpty);
      } else {
        expect(ref['verified_lesson_phrase'], isNotEmpty);
      }
    }
    const lexicalExercise = <String, (int, int, String)>{
      'l1u5_005': (3, 1, 'عَشَاء'),
      'l1u5_004': (3, 3, 'غَدَاء'),
      'l1u5_003': (3, 4, 'فَطُور'),
      'demo6': (5, 4, 'مُدَرِّس'),
      'l1u5_011': (6, 1, 'سَلَطَة'),
      'l1u5_007': (6, 2, 'دَجَاج'),
      'l1u5_006': (6, 3, 'لَحْم'),
      'l1u5_010': (6, 4, 'سَمَك'),
    };
    expect(ids, containsAll(lexicalExercise.keys));
    for (final (offset, e) in lexicalExercise.entries.indexed) {
      final word = words.singleWhere((w) => w.id == e.key);
      final ref = word.bookReferences.singleWhere(
        (r) =>
            r['book'] == 1 && r['chapter'] == 6 && r['index'] == 124 + offset,
      );
      expect(ref['pdf_lesson_page'], 164);
      expect(ref['printed_lesson_page'], 142);
      expect(ref['printed_exercise_number'], 2);
      expect(ref['printed_exercise_row'], e.value.$1);
      expect(ref['printed_column_from_right'], e.value.$2);
      expect(ref['printed_lesson_label'], e.value.$3);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
      expect(ref.containsKey('verified_lesson_phrase'), isFalse);
    }
    const finalParticles = <String, (int, String)>{
      'l1u7_029': (176, 'فِي'),
      'l1u4_032': (178, 'مِنْ'),
      'l1u3_044': (178, 'أَيِّ'),
    };
    expect(ids, containsAll(finalParticles.keys));
    for (final (offset, e) in finalParticles.entries.indexed) {
      final word = words.singleWhere((w) => w.id == e.key);
      final ref = word.bookReferences.singleWhere(
        (r) =>
            r['book'] == 1 && r['chapter'] == 6 && r['index'] == 132 + offset,
      );
      expect(ref['pdf_lesson_page'], e.value.$1);
      expect(ref['printed_lesson_page'], e.value.$1 - 22);
      expect(ref['printed_lesson_label'], e.value.$2);
      expect(ref['verified_lesson_phrase'], isNotEmpty);
      expect(ref.containsKey('printed_glossary_position'), isFalse);
    }
    final morning = words.singleWhere((w) => w.id == 'l1u4_034');
    expect(ids, contains(morning.id));
    final timeCheck = morning.bookReferences.singleWhere(
      (r) =>
          r['book'] == 1 &&
          r['chapter'] == 6 &&
          r['verified_textbook_witness_type'] == 'explicit_dialogue_time_check',
    );
    expect(timeCheck['pdf_lesson_page'], 163);
    expect(timeCheck['printed_lesson_page'], 141);
    expect(timeCheck['printed_exercise_item'], 1);
    expect(
      timeCheck['verified_lesson_phrase'],
      'هَذَا الْحِوَارُ فِي الصَّبَاحِ.',
    );
    expect(timeCheck.containsKey('printed_glossary_position'), isFalse);
    final k = words.singleWhere((w) => w.id == 'l1u6_027');
    final kref = k.bookReferences.singleWhere(
      (r) => r['chapter'] == 6 && r['printed_glossary_position'] == 26,
    );
    expect(kref['verified_lesson_phrase'], 'أَنْتَ كَسْلَانُ.');
    expect(kref['pdf_lesson_page'], 162);
    final all = words.map((w) => w.id);
    for (final id in [
      'bayna_textbook_v1u6_004',
      'bayna_textbook_v1u6_005',
      'bayna_textbook_v1u6_007',
      'bayna_textbook_v1u6_011',
      'bayna_textbook_v1u6_024',
      'bayna_textbook_v1u6_031',
      'bayna_textbook_v1u6_032',
    ]) {
      expect(ids, isNot(contains(id)));
      expect(all, contains(id));
    }
  });
}
