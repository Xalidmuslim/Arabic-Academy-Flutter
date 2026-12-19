#!/usr/bin/env python3
"""Fast, offline validation. Does not build Android or install Flutter."""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "assets/data/corpus_manifest.json"
LEXICAL_ARRAYS = (
    "synonyms", "antonyms", "grammar", "collocations",
    "examples_ar", "additional_meanings_ar",
)
INVALID_SCRIPT = re.compile(r"[A-Za-zА-Яа-яЁё]")
ARABIC_LETTER = re.compile(r"[\u0621-\u064A]")
CASE_ENDINGS = re.compile(r"[\u064B-\u065F\u0670\u06D6-\u06ED]+$")


TEXTBOOK_INDEX_SOURCE = "print_textbook_index_position"
TEXTBOOK_INDEX_PAGES = {
    (1, 1, 1): (235, 257, 48),
    (1, 1, 2): (235, 257, 45),
    (1, 1, 3): (235, 257, 52),
    (1, 1, 4): (235, 257, 36),
    (1, 1, 5): (236, 258, 55),
    (1, 1, 6): (236, 258, 37),
    (1, 1, 7): (236, 258, 42),
    (1, 1, 8): (236, 258, 29),
    (1, 2, 9): (475, 259, 38),
    (1, 2, 10): (475, 259, 42),
    (1, 2, 11): (475, 259, 41),
    (1, 2, 12): (475, 259, 39),
    (1, 2, 13): (476, 260, 27),
    (1, 2, 14): (476, 260, 56),
    (1, 2, 15): (476, 260, 51),
    (1, 2, 16): (476, 260, 47),
    (2, 1, 1): (200, 228, 69),
    (2, 1, 2): (200, 228, 60),
    (2, 1, 3): (200, 228, 71),
    (2, 1, 4): (200, 228, 57),
    (2, 1, 5): (201, 229, 60),
    (2, 1, 6): (201, 229, 65),
    (2, 1, 7): (201, 229, 53),
    (2, 1, 8): (201, 229, 50),
    (2, 2, 9): (434, 228, 68),
    (2, 2, 10): (434, 228, 58),
    (2, 2, 11): (434, 228, 61),
    (2, 2, 12): (434, 228, 53),
    (2, 2, 13): (435, 229, 48),
    (2, 2, 14): (435, 229, 60),
    (2, 2, 15): (435, 229, 52),
    (2, 2, 16): (435, 229, 61),
    (3, 1, 1): (173, 200, 41),
    (3, 1, 2): (173, 200, 39),
    (3, 1, 3): (173, 200, 49),
    (3, 1, 4): (173, 200, 48),
    (3, 1, 5): (174, 201, 42),
    (3, 1, 6): (174, 201, 46),
    (3, 1, 7): (174, 201, 45),
    (3, 1, 8): (174, 201, 56),
    (3, 2, 9): (384, 200, 52),
    (3, 2, 10): (384, 200, 54),
    (3, 2, 11): (384, 200, 58),
    (3, 2, 12): (384, 200, 63),
    (3, 2, 13): (385, 201, 66),
    (3, 2, 14): (385, 201, 76),
    (3, 2, 15): (385, 201, 52),
    (3, 2, 16): (385, 201, 65),
    (4, 1, 1): (200, 218, 64),
    (4, 1, 2): (200, 218, 67),
    (4, 1, 3): (200, 218, 68),
    (4, 1, 4): (200, 218, 53),
    (4, 1, 5): (201, 219, 44),
    (4, 1, 6): (201, 219, 38),
    (4, 1, 7): (201, 219, 33),
    (4, 1, 8): (201, 219, 50),
    (4, 2, 9): (434, 218, 61),
    (4, 2, 10): (434, 218, 45),
    (4, 2, 11): (434, 218, 46),
    (4, 2, 12): (434, 218, 58),
    (4, 2, 13): (435, 219, 40),
    (4, 2, 14): (435, 219, 35),
    (4, 2, 15): (435, 219, 32),
    (4, 2, 16): (435, 219, 50),
}


def validate_unit_indices(book: int, chapter: int, values, glossary_positions) -> None:
    """Preserve positional references across a documented unresolved headword."""
    expected = set(range(1, max(values) + 1)) if values else set()
    # Level 4 part 1, unit 4 position 41: the print alone does not distinguish
    # the month from the adjective. Keep its slot open; see TEXTBOOK_INDEX_AUDIT.
    if (book, chapter) == (4, 4) and 77 not in values and 41 not in glossary_positions:
        if any(pos > 41 and 36 + pos in values for pos in glossary_positions):
            expected.discard(77)
    # Level 4 part 2, unit 10 position 11: the gloss (عضو) conflicts
    # with the numeral used in the lesson. Retain the gap at index 36.
    if (book, chapter) == (4, 10) and 36 not in values and 11 not in glossary_positions:
        if any(pos > 11 and 25 + pos in values for pos in glossary_positions):
            expected.discard(36)
    assert set(values) == expected, (
        f"Non-contiguous indices in book {book} chapter {chapter}")


def textbook_position(ref: dict) -> int:
    """Check positional evidence, not the lexicographic accuracy of an entry."""
    assert ref["source_type"] == TEXTBOOK_INDEX_SOURCE, ref
    key = (ref["book"], ref["part"], ref["chapter"])
    printed, pdf, count = TEXTBOOK_INDEX_PAGES[key]
    assert ref["printed_glossary_page"] == printed, ref
    assert ref["pdf_glossary_page"] == pdf, ref
    assert ref["source_url"].endswith(f".pdf#page={pdf}"), ref
    assert bool(ref["attribution_note"]), ref
    if key == (2, 1, 1) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and 29 <= lesson_pdf <= 49, ref
        assert ref["printed_lesson_page"] == lesson_pdf - 28, ref
    if key == (2, 2, 9) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and 25 <= lesson_pdf < 50, ref
        assert ref["printed_lesson_page"] == lesson_pdf + 206, ref
    if key == (2, 2, 10) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and 48 <= lesson_pdf <= 67, ref
        assert ref["printed_lesson_page"] == lesson_pdf + 206, ref
    if key == (2, 2, 11) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and 74 <= lesson_pdf <= 93, ref
        assert ref["printed_lesson_page"] == lesson_pdf + 206, ref
    if key == (2, 2, 12) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and 96 <= lesson_pdf <= 115, ref
        assert ref["printed_lesson_page"] == lesson_pdf + 206, ref
    if key == (2, 2, 13) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and 122 <= lesson_pdf <= 141, ref
        assert ref["printed_lesson_page"] == lesson_pdf + 206, ref
    if key == (2, 2, 14) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and 144 <= lesson_pdf <= 163, ref
        assert ref["printed_lesson_page"] == lesson_pdf + 206, ref
    if key == (2, 2, 15) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and 170 <= lesson_pdf <= 190, ref
        assert ref["printed_lesson_page"] == lesson_pdf + 206, ref
    if key == (2, 2, 16) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and 192 <= lesson_pdf <= 211, ref
        assert ref["printed_lesson_page"] == lesson_pdf + 206, ref
    if key == (3, 1, 1) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and (28 <= lesson_pdf <= 45 or 220 <= lesson_pdf <= 221), ref
        offset = 26 if lesson_pdf <= 45 else 27
        assert ref["printed_lesson_page"] == lesson_pdf - offset, ref
    if key == (3, 1, 2) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and 48 <= lesson_pdf <= 50, ref
        assert ref["printed_lesson_page"] == lesson_pdf - 26, ref
    if key == (3, 1, 3) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and 68 <= lesson_pdf <= 73, ref
        assert ref["printed_lesson_page"] == lesson_pdf - 26, ref
    if key == (3, 1, 4) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and 88 <= lesson_pdf <= 90, ref
        assert ref["printed_lesson_page"] == lesson_pdf - 26, ref
    if key == (3, 1, 5) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and 114 <= lesson_pdf <= 116, ref
        assert ref["printed_lesson_page"] == lesson_pdf - 26, ref
    if key == (3, 1, 6) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and 134 <= lesson_pdf <= 139, ref
        assert ref["printed_lesson_page"] == lesson_pdf - 26, ref
    if key == (3, 1, 7) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and (154 <= lesson_pdf <= 160 or lesson_pdf == 228), ref
        assert ref["printed_lesson_page"] == lesson_pdf - (27 if lesson_pdf == 228 else 26), ref
    if key == (3, 1, 8) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and 174 <= lesson_pdf <= 175, ref
        assert ref["printed_lesson_page"] == lesson_pdf - 26, ref
    if key == (3, 2, 9) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and 22 <= lesson_pdf <= 23, ref
        assert ref["printed_lesson_page"] == lesson_pdf + 184, ref
    if key == (3, 2, 10) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and lesson_pdf in {42, 43, 222}, ref
        assert ref["printed_lesson_page"] == lesson_pdf + 184, ref
    if key == (3, 2, 11) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and lesson_pdf in {62, 63, 64}, ref
        assert ref["printed_lesson_page"] == lesson_pdf + 184, ref
    if key == (3, 2, 12) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and lesson_pdf in {82, 83}, ref
        assert ref["printed_lesson_page"] == lesson_pdf + 184, ref
    if key == (3, 2, 13) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and lesson_pdf in {108, 109}, ref
        assert ref["printed_lesson_page"] == lesson_pdf + 184, ref
    if key == (4, 1, 1) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and lesson_pdf == 21, ref
        assert ref["printed_lesson_page"] == lesson_pdf - 18, ref
    if key == (4, 1, 2) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and lesson_pdf == (44 if ref["printed_glossary_position"] == 61 else 43), ref
        assert ref["printed_lesson_page"] == lesson_pdf - 18, ref
    if key == (4, 1, 3) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        witness = {3: 77, 5: 83, 18: 78}.get(ref["printed_glossary_position"], 65)
        assert type(lesson_pdf) is int and lesson_pdf == witness, ref
        assert ref["printed_lesson_page"] == lesson_pdf - 18, ref
    if key == (4, 1, 4) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        witness = {18: 99, 20: 93}.get(ref["printed_glossary_position"], 87)
        assert type(lesson_pdf) is int and lesson_pdf == witness, ref
        assert ref["printed_lesson_page"] == lesson_pdf - 18, ref
    if key == (4, 1, 5) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = ref["pdf_lesson_page"]
        assert type(lesson_pdf) is int and lesson_pdf == 119, ref
        assert ref["printed_lesson_page"] == lesson_pdf - 18, ref
    if key == (4, 1, 6) and ref.get("pdf_lesson_page") is not None:
        assert ref["pdf_lesson_page"] == 143 and ref["printed_lesson_page"] == 125, ref
    if key == (4, 1, 7) and ref.get("pdf_lesson_page") is not None:
        lesson_pdf = 184 if ref["printed_glossary_position"] == 32 else 165
        assert ref["pdf_lesson_page"] == lesson_pdf and ref["printed_lesson_page"] == lesson_pdf - 18, ref
    if key == (4, 1, 8) and ref.get("pdf_lesson_page") is not None:
        assert ref["pdf_lesson_page"] == 187 and ref["printed_lesson_page"] == 169, ref
    if key == (4, 2, 9) and ref.get("pdf_lesson_page") is not None:
        witness = 236 if ref["printed_glossary_position"] == 27 else 21
        assert ref["pdf_lesson_page"] == witness and ref["printed_lesson_page"] == witness + 216, ref
    if key == (4, 2, 10) and ref.get("pdf_lesson_page") is not None:
        assert ref["pdf_lesson_page"] == 43 and ref["printed_lesson_page"] == 259, ref
    if key == (4, 2, 11) and ref.get("pdf_lesson_page") is not None:
        assert ref["pdf_lesson_page"] == 63 and ref["printed_lesson_page"] == 279, ref
    if key == (4, 2, 12) and ref.get("pdf_lesson_page") is not None:
        assert ref["pdf_lesson_page"] == 85 and ref["printed_lesson_page"] == 301, ref
    if key == (4, 2, 13) and ref.get("pdf_lesson_page") is not None:
        assert ref["pdf_lesson_page"] == 117 and ref["printed_lesson_page"] == 333, ref
    if key == (4, 2, 14) and ref.get("pdf_lesson_page") is not None:
        assert ref["pdf_lesson_page"] == 139 and ref["printed_lesson_page"] == 355, ref
    if key == (4, 2, 15) and ref.get("pdf_lesson_page") is not None:
        assert ref["pdf_lesson_page"] == 161 and ref["printed_lesson_page"] == 377, ref
    if key == (4, 2, 16) and ref.get("pdf_lesson_page") is not None:
        assert ref["pdf_lesson_page"] == 183 and ref["printed_lesson_page"] == 399, ref
    pos = ref["printed_glossary_position"]
    assert type(pos) is int and 1 <= pos <= count, ref
    return pos


def load_corpus() -> dict:
    """Read the manifest in a stable order, preserving the first headword ID."""
    doc = json.loads(MANIFEST.read_text(encoding="utf-8"))
    chunks = doc.get("files")
    assert isinstance(chunks, list) and chunks, "Empty corpus manifest"
    entries = []
    by_headword = {}

    def references(entry):
        refs = entry.get("book_references")
        if refs is not None:
            return [dict(ref) for ref in refs]
        return [dict(entry["book_reference"])] if entry.get("book_reference") else []

    for filename in chunks:
        assert isinstance(filename, str) and filename, "Invalid corpus chunk path"
        path = Path(filename)
        if not path.is_absolute():
            path = ROOT / path
        assert path.is_file(), f"Missing corpus chunk: {filename}"
        part = json.loads(path.read_text(encoding="utf-8"))
        for raw in part.get("entries", []):
            entry = dict(raw)
            word = entry["arabic"]
            existing = by_headword.get(word)
            if existing is None:
                by_headword[word] = entry
                entries.append(entry)
            else:
                refs = references(existing)
                for ref in references(entry):
                    if not any(r["book"] == ref["book"] and
                               r["chapter"] == ref["chapter"] for r in refs):
                        refs.append(ref)
                existing["book_references"] = refs
                # Each chunk may define an independent contextual meaning of
                # the same headword. Keep the first definition primary, but
                # retain later substantive primary definitions as secondary senses.
                incoming_meaning = entry.get("meaning_ar")
                if (isinstance(incoming_meaning, str)
                        and len(incoming_meaning) >= 14
                        and incoming_meaning != existing.get("meaning_ar")):
                    senses = list(existing.get("additional_meanings_ar") or [])
                    if incoming_meaning not in senses:
                        senses.append(incoming_meaning)
                    existing["additional_meanings_ar"] = senses
                for field in LEXICAL_ARRAYS:
                    previous = list(existing.get(field) or [])
                    for value in entry.get(field) or []:
                        if value not in previous:
                            previous.append(value)
                    if previous:
                        existing[field] = previous
                if not existing.get("usage_note_ar") and entry.get("usage_note_ar"):
                    existing["usage_note_ar"] = entry["usage_note_ar"]

    return {"entries": entries, "files": chunks}


def validate() -> dict:
    root = load_corpus()
    entries = root.get("entries")
    assert isinstance(entries, list) and entries, "Missing entries"
    ids: set[str] = set()
    exact_words: set[str] = set()
    positions: dict[tuple[int, int], dict[int, str]] = defaultdict(dict)
    referenced = set()
    textbook_positions: dict[tuple[int, int], set[int]] = defaultdict(set)

    for item in entries:
        wid = item.get("id")
        word = item.get("arabic")
        meaning = item.get("meaning_ar")
        assert isinstance(wid, str) and wid, "Missing ID"
        assert wid not in ids, f"Duplicate ID: {wid}"
        ids.add(wid)
        assert isinstance(word, str) and ARABIC_LETTER.search(word), wid
        assert word not in exact_words, f"Duplicate headword: {word}"
        exact_words.add(word)
        assert isinstance(meaning, str) and len(meaning) >= 14, f"Unexplained word: {word}"
        assert ARABIC_LETTER.search(meaning), f"No Arabic definition: {word}"
        assert isinstance(item.get("usage_note_ar"), str), f"Missing usage note: {word}"
        lexical = [word, meaning, item["usage_note_ar"]]
        for field in LEXICAL_ARRAYS:
            values = item.get(field)
            assert isinstance(values, list), f"{field} missing for {word}"
            assert all(isinstance(v, str) for v in values), f"Bad {field} for {word}"
            lexical.extend(values)
        for text in lexical:
            assert not INVALID_SCRIPT.search(text), f"Unexpected Latin/Cyrillic in {word}: {text}"
        # Newly authored complete lesson cards must have practical examples.
        if str(wid).startswith(("l1u", "l2u")):
            assert item["grammar"], f"No grammar: {word}"
            assert item["collocations"], f"No collocation: {word}"
            assert item["examples_ar"], f"No example: {word}"

        refs = item.get("book_references")
        if refs is None:
            refs = [item["book_reference"]] if item.get("book_reference") else []
        assert isinstance(refs, list), f"Bad chapter refs for {word}"
        for ref in refs:
            assert isinstance(ref, dict), f"Bad ref for {word}"
            book, chapter, index = ref.get("book"), ref.get("chapter"), ref.get("index")
            assert isinstance(book, int) and 1 <= book <= 4 and isinstance(chapter, int) and 1 <= chapter <= 16, f"Bad level/chapter for {word}"
            assert isinstance(index, int) and index >= 1, f"Bad index for {word}"
            key = (book, chapter)
            assert index not in positions[key], (
                f"Position {index} duplicated in chapter {chapter}: "
                f"{word}, {positions[key].get(index)}")
            positions[key][index] = word
            referenced.add(wid)
            assert not ref.get("official_end_glossary_checked", False), (
                f"Unverified chapter marked official: {word}")
            if ref.get("source_type") == TEXTBOOK_INDEX_SOURCE:
                pos = textbook_position(ref)
                assert pos not in textbook_positions[key], (key, pos, word)
                textbook_positions[key].add(pos)
            elif ref.get("source_type") == "print_textbook_lesson_word":
                assert not any(k in ref for k in (
                    "printed_glossary_position", "printed_glossary_page", "pdf_glossary_page")), ref
                part = ref.get("part")
                printed, pdf = ref.get("printed_lesson_page"), ref.get("pdf_lesson_page")
                assert (book, part, chapter) in TEXTBOOK_INDEX_PAGES, ref
                assert type(printed) is int and printed > 0, ref
                assert type(pdf) is int and pdf > 0, ref
                assert ref["source_url"].endswith(f".pdf#page={pdf}"), ref
                assert bool(ref["attribution_note"]), ref
                if (book, part, chapter) == (1, 1, 1):
                    assert 1 <= printed <= 26 and pdf == printed + 22, ref

    for (book, chapter), values in sorted(positions.items()):
        validate_unit_indices(book, chapter, values, textbook_positions[book, chapter])
    assert {(1, c) for c in range(1, 17)}.issubset(set(positions)), (
        "Not all 16 level-one unit lists are represented")
    return {
        "entries": len(entries),
        "referenced_entries": len(referenced),
        "chapters": {
            f"{b}.{c}": len(v) for (b, c), v in sorted(positions.items())
        },
        "status": "structurally valid; NOT proofread against official book",
    }


if __name__ == "__main__":
    print(json.dumps(validate(), indent=2, ensure_ascii=False))
