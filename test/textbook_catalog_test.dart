import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/textbook_catalog.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Course and extras partition the real corpus without changing IDs', () {
    final files =
        jsonDecode(
              File('assets/data/corpus_manifest.json').readAsStringSync(),
            )['files']
            as List;
    final words = decodeAndMergeCorpora(
      files.map((p) => File(p as String).readAsStringSync()).toList(),
    );
    final catalog = TextbookCatalog(words);
    expect(catalog.chapters, {
      for (var b = 1; b <= 4; b++) b: List.generate(16, (i) => i + 1),
    });
    final extraIds = catalog.extras.map((w) => w.id).toSet();
    final courseIds = {
      for (var b = 1; b <= 4; b++) ...catalog.volume(b).map((w) => w.id),
    };
    expect(courseIds.intersection(extraIds), isEmpty);
    expect(courseIds.union(extraIds), words.map((w) => w.id).toSet());
    expect(catalog.topic(3, 14), hasLength(76));
    final firstTopic = catalog.topic(1, 1).map((w) => w.id);
    expect(
      firstTopic,
      containsAll([
        for (final n in [55, 56, 57, 58]) 'level1_topic1_0$n',
        'ch1_59',
        'ch1_60',
        'ch1_61',
        'ch1_62',
        for (final n in [95, 96, 97, 98]) 'bayna_textbook_v1u1_lesson_$n',
      ]),
    );
    expect(catalog.coveredPositions(1, 1), 48);
    expect(
      isVerifiedTextbookReference({
        'source_type': 'print_textbook_lesson_word',
        'book': 1,
        'part': 1,
        'chapter': 1,
        'printed_lesson_page': 5,
        'pdf_lesson_page': 27,
        'index': 59,
        'source_url': 'https://example.test/book.pdf#page=27',
        'printed_glossary_position': 49,
      }),
      isFalse,
    );

    const familyFormulaPositions = {6, 22, 33, 42};
    const familyFormulaIds = {
      'bayna_textbook_v1u2_006',
      'bayna_textbook_v1u2_022',
      'bayna_textbook_v1u2_033',
      'bayna_textbook_v1u2_042',
    };
    expect(catalog.topic(1, 2), hasLength(59));
    expect(
      catalog
          .topic(1, 2)
          .map((w) => w.id)
          .toSet()
          .intersection(familyFormulaIds),
      isEmpty,
    );
    expect(words.map((w) => w.id), containsAll(familyFormulaIds));
    expect(catalog.coveredPositions(1, 2), 45);

    const housingFormulaPositions = {8, 36, 37, 39, 52};
    const housingFormulaIds = {
      'bayna_textbook_v1u3_008',
      'bayna_textbook_v1u3_036',
      'bayna_textbook_v1u3_037',
      'bayna_textbook_v1u3_039',
      'bayna_textbook_v1u3_052',
    };
    expect(
      catalog
          .topic(1, 3)
          .map((w) => w.id)
          .toSet()
          .intersection(housingFormulaIds),
      isEmpty,
    );
    expect(words.map((w) => w.id), containsAll(housingFormulaIds));
    expect(catalog.coveredPositions(1, 3), 52);
    const prayerFormulaPositions = {4, 5, 7, 11, 24, 31, 32};
    const studyFormulaPositions = {11, 13, 25, 31, 32, 33, 39, 42};
    const workFormulaPositions = {4, 19, 20, 21, 22, 24, 25};
    final studyIndexCards = catalog
        .topic(1, 7)
        .where(
          (word) => word.bookReferences.any(
            (ref) =>
                ref['book'] == 1 &&
                ref['chapter'] == 7 &&
                ref['source_type'] == 'print_textbook_index_position',
          ),
        );
    expect(studyIndexCards, hasLength(33));
    expect(catalog.coveredPositions(1, 7), 42);
    for (final position in studyFormulaPositions) {
      final phrases = words.where(
        (w) => w.bookReferences.any(
          (ref) =>
              isVerifiedTextbookReference(ref) &&
              ref['book'] == 1 &&
              ref['chapter'] == 7 &&
              ref['printed_glossary_position'] == position,
        ),
      );
      expect(phrases, isNotEmpty);
      expect(
        catalog
            .topic(1, 7)
            .map((w) => w.id)
            .toSet()
            .intersection(phrases.map((w) => w.id).toSet()),
        isEmpty,
      );
    }
    bool excluded(int volume, int chapter, Object? position) =>
        volume == 1 &&
        ((chapter == 2 && familyFormulaPositions.contains(position)) ||
            (chapter == 3 && housingFormulaPositions.contains(position)) ||
            (chapter == 6 && prayerFormulaPositions.contains(position)) ||
            (chapter == 7 && studyFormulaPositions.contains(position)) ||
            (chapter == 8 && workFormulaPositions.contains(position)));

    final seenPositions = <String>{};
    for (final volume in catalog.chapters.entries) {
      for (final chapter in volume.value) {
        final topic = catalog.topic(volume.key, chapter);
        final expectedCount = expectedTextbookPositions(volume.key, chapter)!;
        final knownGap = volume.key == 4 && (chapter == 4 || chapter == 10);
        expect(
          catalog.coveredPositions(volume.key, chapter),
          inInclusiveRange(expectedCount - (knownGap ? 1 : 0), expectedCount),
        );

        final expected = <String>{
          for (final w in words)
            if (w.bookReferences.any(
              (ref) =>
                  isVerifiedTextbookReference(ref) &&
                  ref['book'] == volume.key &&
                  ref['chapter'] == chapter &&
                  !excluded(
                    volume.key,
                    chapter,
                    ref['printed_glossary_position'],
                  ),
            ))
              w.id,
        };
        expect(topic.map((w) => w.id), unorderedEquals(expected));
        var previous = 0;
        for (final word in topic) {
          final positions =
              word.bookReferences
                  .where(
                    (ref) =>
                        isVerifiedTextbookReference(ref) &&
                        ref['book'] == volume.key &&
                        ref['chapter'] == chapter &&
                        !excluded(
                          volume.key,
                          chapter,
                          ref['printed_glossary_position'],
                        ),
                  )
                  .map((ref) => ref['printed_glossary_position'] as int?)
                  .whereType<int>()
                  .toList()
                ..sort();
          if (positions.isEmpty) continue;
          expect(positions.first, greaterThanOrEqualTo(previous));
          previous = positions.first;
          seenPositions.addAll(
            positions.map((p) => '${volume.key}:$chapter:$p'),
          );
        }
      }
    }
    expect(
      seenPositions.length,
      greaterThanOrEqualTo(
        3261 -
            housingFormulaPositions.length -
            prayerFormulaPositions.length -
            studyFormulaPositions.length -
            workFormulaPositions.length,
      ),
    );
  });
}
