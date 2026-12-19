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
                  ref['chapter'] == chapter,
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
                        ref['chapter'] == chapter,
                  )
                  .map((ref) => ref['printed_glossary_position'] as int)
                  .toList()
                ..sort();
          expect(positions.first, greaterThanOrEqualTo(previous));
          previous = positions.first;
          seenPositions.addAll(
            positions.map((p) => '${volume.key}:$chapter:$p'),
          );
        }
      }
    }
    expect(seenPositions.length, greaterThanOrEqualTo(3265));
  });
}
