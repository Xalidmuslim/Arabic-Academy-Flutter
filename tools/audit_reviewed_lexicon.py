#!/usr/bin/env python3
"""Audit source-backed enrichments without modifying or fabricating lexicon data.

Run from repository root:
    python3 tools/audit_reviewed_lexicon.py
"""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "assets/data"
TASHKEEL = re.compile(r"[\u064b-\u065f\u0670\u06d6-\u06ed\u0640]")
ARABIC = re.compile(r"[\u0621-\u064a]")


def normalize(word):
    word = TASHKEEL.sub("", word)
    word = re.sub(r"[إأٱآ]", "ا", word).replace("ى", "ي")
    return word.strip().lower()


def vocalized_key(word):
    """Compare fully diacritized Arabic after canonical mark-order sorting.

    Unlike normalize(), this intentionally preserves vowel choice and hamza.
    """
    return re.sub(r"[\u064b-\u065f\u0670]+",
                  lambda m: "".join(sorted(m.group(0))), word)


def main():
    manifest = json.loads((DATA / "corpus_manifest.json").read_text(encoding="utf-8"))
    reviewed = json.loads((DATA / "reviewed_articles_v1.json").read_text(encoding="utf-8"))
    assert reviewed["schema_version"] == 2
    headwords = set()
    norm_counts = Counter()
    original = {}
    for file in manifest["files"]:
        path = ROOT / file
        items = json.loads(path.read_text(encoding="utf-8"))["entries"]
        for entry in items:
            headword = entry["arabic"]
            if headword not in headwords:
                headwords.add(headword)
                norm_counts[vocalized_key(headword)] += 1
                original[headword] = entry

    # Scan-derived article references are checked against the corresponding
    # independently authored corpus entries; the 244 MB scan stays outside Git.
    source_chunk_name = "assets/data/entries_bayna_scan_verified_20261112.json"
    assert source_chunk_name in manifest["files"]
    source_chunk = json.loads((ROOT / source_chunk_name).read_text(encoding="utf-8"))
    source_words = source_chunk["entries"]
    assert len(source_words) >= 571
    assert len({e["id"] for e in source_words}) == len(source_words)
    assert len({e["arabic"] for e in source_words}) == len(source_words)
    expected_scan = "a2d98cbf6cd309bac2ac072e09679260b1fa20dec0af4cfa7ddf82d7fae2f995"
    contained_form = "printed_form_attested_within_article"
    earlier_contained_plural = "printed_plural_and_examples_under_singular_headword"
    review_kinds = {
        contained_form,
        earlier_contained_plural,
        "visual_check_of_user_supplied_scan_12383_pdf",
        "scan_page_inspected_first_pass_pending_linguistic_proofread",
        "attested_print_kasra_and_definition_fatha_both_recorded",
        "source_headword_mismatch_requires_relocation",
    }
    indexed_articles = {e["arabic"]: e for e in reviewed["entries"]
                        if e.get("source_review") in review_kinds}
    expected_mismatches = {
        "bayna_scan_v1_007": "أَبْغَضُ",
        "bayna_scan_v1_032": "إِثْمٌ",
        "bayna_scan_v1_047": "أَجَّرَ",  # print أَجَّرَ belongs to separate existing ID
        "bayna_scan_v1_179": "أَرْبَع",
        "bayna_scan_v1_204": "أَرْذَل",
        "bayna_scan_v1_276": "إِسْكَاف",
        "bayna_scan_v1_286": "أَسْمَعُ",
        "bayna_scan_v1_289": "أَسْنِمَة",
        "bayna_scan_v1_312": "أَشْبَهَ",
        "bayna_scan_v1_378": "أُضْحِيَّةٌ",
        "bayna_scan_v1_503": "أَفْحَشَ",
        "bayna_scan_v1_523": "أَفْقَرُ",
        "bayna_scan_v1_543": "أَقْدَرَ",
        "bayna_scan_v1_548": "أَقْزَامٌ",
        "bayna_scan_v1_553": "أَقْصَى",  # Printed verb, not the homographic elative.
    }
    source_page_mismatches = set()
    for entry in source_words:
        prov = entry["source_provenance"]
        revoked_pages = {"bayna_scan_v1_007": (6, 2), "bayna_scan_v1_032": (7, 3), "bayna_scan_v1_047": (8, 4),
                         "bayna_scan_v1_204": (14, 10), "bayna_scan_v1_276": (17, 13), "bayna_scan_v1_286": (17, 13),
                         "bayna_scan_v1_289": (18, 14), "bayna_scan_v1_312": (18, 14),
                         "bayna_scan_v1_378": (21, 17), "bayna_scan_v1_503": (28, 24), "bayna_scan_v1_523": (28, 24),
                         "bayna_scan_v1_543": (29, 25), "bayna_scan_v1_548": (29, 25),
                         "bayna_scan_v1_553": (30, 26)}
        detached = entry["id"] in revoked_pages
        if detached:
            assert prov["pdf_page"] is None and prov["printed_page"] is None
            assert prov["scan_sha256"] is None
            assert prov["text_status"] == "print_dictionary_attribution_revoked_source_not_located"
            history = prov["misattribution_history"]
            assert (history["pdf_page"], history["printed_page"]) == revoked_pages[entry["id"]]
            assert history["printed_headword"] == expected_mismatches[entry["id"]]
        else:
            assert 5 <= prov["pdf_page"] <= 30 and prov["pdf_page"] not in (24, 25), (
                f"Uninspected source page: {entry['arabic']}")
        assert entry.get("meaning_ar") and entry.get("grammar") and entry.get("examples_ar")
        assert all(ARABIC.search(part) and TASHKEEL.search(part)
                   for part in [entry["meaning_ar"], *entry["grammar"], *entry["examples_ar"]])
        article = indexed_articles.get(entry["arabic"])
        assert article is not None, f"Missing source-backed article: {entry['arabic']}"
        assert article["source_pdf_page"] == prov["pdf_page"]
        assert article["source_printed_page"] == prov["printed_page"]
        assert article["definition"][0]["ar"] == entry["meaning_ar"]
        assert [g["ar"] for g in article["grammar"]] == entry["grammar"]
        assert [g["ar"] for g in article["examples"]] == entry["examples_ar"]
        proof = entry.get("visual_verification") or {}
        if proof.get("status") == "source_headword_mismatch_requires_relocation":
            assert entry["id"] in expected_mismatches, (
                f"Unreviewed source-page mismatch: {entry['id']}")
            printed = expected_mismatches[entry["id"]]
            if printed is not None:
                assert proof.get("printed_headword") == printed, (
                    f"Wrong printed heading for {entry['arabic']}")
                if detached:
                    assert prov["text_status"] == "print_dictionary_attribution_revoked_source_not_located"
                else:
                    assert prov["text_status"] == (
                        f"unmatched_printed_lemma_source_page_{prov['pdf_page']}_relocation_required")
            else:
                assert prov["text_status"] == "source_headword_mismatch_requires_relocation"
            source_page_mismatches.add(entry["id"])
        elif proof.get("status") == contained_form:
            if entry["id"] == "bayna_scan_v1_223":
                assert (prov["pdf_page"], prov["printed_page"]) == (15, 11)
                assert proof["printed_headword"] == "أَرْمَل"
                assert proof["attested_form"] == entry["arabic"] == "أَرَامِلُ"
                assert proof["evidence_scope"] == "printed_plural_in_article_not_a_separate_headword"
            else:
                assert entry["id"] == "bayna_scan_v1_259"
                assert (prov["pdf_page"], prov["printed_page"]) == (16, 12)
                assert entry["arabic"] == "أَسْرٌ"
                assert proof["printed_headword"] == "أَسَرَ"
                assert proof["attested_form"] == "أَسْرًا"
                assert proof["evidence_scope"] == "printed_accusative_verbal_noun_in_article_not_a_separate_headword"
                history = proof["previous_standalone_attribution"]
                assert history["status"] == "source_headword_mismatch_requires_relocation"
                assert history["printed_headword"] == "أُسَر"
            assert prov["text_status"] == article["source_review"] == contained_form
            assert article["visual_verification"] == proof
        elif article["source_review"] == earlier_contained_plural:
            assert entry["arabic"] == "أُجُورٌ"
            assert (prov["pdf_page"], prov["printed_page"]) == (7, 3)
            assert proof["status"] == "printed_plural_visible_not_separate_headword"
            assert proof["printed_headword"] == "أَجْرٌ"
            assert prov["text_status"] == "plural_attested_under_singular_headword_not_separate_headword"
            assert article["visual_verification"] == proof
        elif proof.get("status") == "attested_print_kasra_modern_dictionary_fatha_retained":
            assert entry["id"] == "bayna_scan_v1_287"
            assert (prov["pdf_page"], prov["printed_page"]) == (18, 14)
            assert entry["arabic"] == "إِسْمَنْتٌ"
            assert proof["printed_headword"] == prov["printed_headword"] == "إِسْمِنْت"
            assert proof["examples_status"] == "independently_authored_and_i3rab_reviewed"
            assert article["visual_verification"] == proof
            assert prov["text_status"] == proof["status"]
        elif proof.get("status") == "print_headword_and_definition_vowels_compared":
            assert entry["id"] == "bayna_scan_v1_272" and entry["arabic"] == "إِسْفَنْجٌ"
            assert (prov["pdf_page"], prov["printed_page"]) == (17, 13)
            assert proof["printed_headword"] == "إِسْفِنْج"
            assert proof["printed_definition_name"] == "الْإِسْفَنْج"
            assert proof["examples_status"] == "independently_authored_and_i3rab_reviewed"
            assert article["visual_verification"] == proof
            assert prov["text_status"] == article["source_review"] == "attested_print_kasra_and_definition_fatha_both_recorded"
        elif prov["pdf_page"] >= 14:
            assert prov["text_status"] == "arabic_first_pass_page_inspected_pending_independent_proofread"
        assert entry["arabic"] in original
        if not detached:
            assert prov["scan_sha256"] == expected_scan
            assert isinstance(prov["pdf_page"], int) and 1 <= prov["pdf_page"] <= 404
            assert isinstance(prov["printed_page"], int) and prov["printed_page"] >= 1
        assert entry["sources"]
        assert not re.search(r"[\u0400-\u04ff]", str(entry)), (
            f"Cyrillic in Arabic corpus entry: {entry['arabic']}")
    coverage = Counter()
    for entry in original.values():
        for field in ("grammar", "synonyms", "antonyms", "collocations", "examples_ar"):
            if entry.get(field):
                coverage[field] += 1
        if entry.get("usage_note_ar"):
            coverage["usage_note_ar"] += 1

    seen = set()
    effective = 0
    visually_checked = 0
    first_pass = 0
    mismatched_reviewed = 0
    for article in reviewed["entries"]:
        word = article["arabic"]
        key = vocalized_key(word)
        assert key and key not in seen, f"Duplicate reviewed headword: {word}"
        seen.add(key)
        assert "translation_ru" not in article, f"Russian translation field present: {word}"
        if "source_review" in article:
            assert article["source_review"] in review_kinds, (
                f"Unrecognized scan review marker: {word}")
            if word in {"أَضْحَى", "أَفْحَشُ", "أَفْقَرَ", "أَقْدَرُ", "أَقْرَانٌ", "أَقْصَى", "أَبْغَضَ", "أَثِمَ", "أَجَرَ", "أَرْذَالٌ", "إِسْكَانٌ", "أَسْمَعَ", "أَسِنَّةٌ", "أَشْبَهُ"}:
                assert article.get("source_pdf_page") is None
                assert article.get("source_printed_page") is None
                assert article["source_review"] == "source_headword_mismatch_requires_relocation"
                assert article.get("source_attribution_status") == "printed_location_disproved_not_reassigned"
            else:
                assert type(article.get("source_pdf_page")) is int and (
                    1 <= article["source_pdf_page"] <= 404), f"Bad PDF page: {word}"
                assert type(article.get("source_printed_page")) is int and (
                    article["source_printed_page"] >= 1), f"Bad printed page: {word}"
            if article["source_review"] == "visual_check_of_user_supplied_scan_12383_pdf":
                visually_checked += 1
            elif article["source_review"] == earlier_contained_plural:
                assert word == "أُجُورٌ"
                assert article["visual_verification"]["status"] == "printed_plural_visible_not_separate_headword"
            elif article["source_review"] == contained_form:
                assert word in {"أَرَامِلُ", "أَسْرٌ"}
                assert article["visual_verification"]["status"] == contained_form
            elif article["source_review"] == "attested_print_kasra_and_definition_fatha_both_recorded":
                assert word == "إِسْفَنْجٌ"
                assert article["visual_verification"]["status"] == "print_headword_and_definition_vowels_compared"
            elif article["source_review"] == "scan_page_inspected_first_pass_pending_linguistic_proofread":
                first_pass += 1
            else:
                assert article["visual_verification"]["status"] == "source_headword_mismatch_requires_relocation"
                mismatched_reviewed += 1
        assert article.get("source_urls"), f"No sources: {word}"
        assert all(s.startswith("https://") for s in article["source_urls"])
        for field in ("definition", "grammar", "examples", "important"):
            assert article.get(field), f"Missing mandatory {field}: {word}"
        for field in ("definition", "grammar", "examples", "important", "synonyms", "contrasts"):
            for fact in article.get(field, []):
                arabic = fact.get("ar", "")
                assert "ru" not in fact, f"Russian note field present in {word}: {field}"
                assert ARABIC.search(arabic) and TASHKEEL.search(arabic), (
                    f"Missing Arabic or vocalization in {word}: {field}: {arabic}")
                assert not re.search(r"[\u0400-\u04ff]", arabic), (
                    f"Cyrillic in Arabic fact: {word}: {field}")
        if norm_counts[key] == 1 or word in headwords:
            # The Flutter matcher prefers an exact, written headword when
            # canonically equivalent combining-mark orders collide.
            effective += 1
        else:
            print(f"NOT ATTACHED: {word}: {norm_counts[key]} equivalent headwords")

    relations = json.loads((DATA / "lexical_relations_v1.json").read_text(encoding="utf-8"))
    assert relations["schema_version"] == 1
    assert "translation_ru" not in relations
    assert all(not re.search(r"[\u0400-\u04ff]", str(pair))
               for pair in relations["pairs"]), "Cyrillic relation found"
    relation_seen = set()
    relation_added = {"synonym": set(), "antonym": set()}
    verified_files = {}
    for pair in relations["pairs"]:
        kind = pair["kind"]
        left, right = pair["left"], pair["right"]
        assert kind in relation_added, f"Unsupported relation kind: {kind}"
        assert left != right and normalize(left) != normalize(right)
        assert left in headwords and right in headwords, (
            f"Unmatched word: {left} / {right}")
        for headword in (left, right):
            assert ARABIC.search(headword) and TASHKEEL.search(headword), (
                f"Missing Arabic vocalization: {headword}")
        key = (kind, *sorted((left, right)))
        assert key not in relation_seen, f"Duplicate relation: {key}"
        relation_seen.add(key)
        file = pair["evidence_file"]
        assert file in manifest["files"], f"Unlisted evidence file: {file}"
        if file not in verified_files:
            verified_files[file] = {
                entry["arabic"] for entry in
                json.loads((ROOT / file).read_text(encoding="utf-8"))["entries"]
            }
        assert left in verified_files[file] and right in verified_files[file], (
            f"Pair lacks corpus evidence: {left} / {right}")
        relation_added[kind].update((left, right))

    synonyms_after = sum(
        bool(entry.get("synonyms")) or word in relation_added["synonym"]
        for word, entry in original.items())
    antonyms_after = sum(
        bool(entry.get("antonyms")) or word in relation_added["antonym"]
        for word, entry in original.items())
    print(f"Lexical relationships: {len(relation_seen)} pairs")
    print(f"Synonym coverage with overlay: {synonyms_after} / {len(headwords)}")
    print(f"Antonym coverage with overlay: {antonyms_after} / {len(headwords)}")
    print(f"Distinct relationship endpoints: {len(relation_added['synonym'] | relation_added['antonym'])}")
    print("CAUTION: Pair evidence is existing original corpus definitions, not verified verbatim against the published dictionary.")

    print(f"Independently authored Arabic entries checked against scan: {len(source_words)}")
    page_count = len({e['source_provenance']['pdf_page'] for e in source_words
                      if isinstance(e['source_provenance']['pdf_page'], int)})
    assert source_page_mismatches == set(expected_mismatches), "Every confirmed mismatch must remain tracked until resolved"
    print(f"Explicit source-page mismatches pending relocation: {source_page_mismatches}")
    print(f"PDF pages represented by source-linked articles: {page_count}")
    print(f"Corpus: {len(headwords)} unique exact vocalized headwords")
    for field in ("grammar", "synonyms", "antonyms", "collocations", "examples_ar", "usage_note_ar"):
        print(f"Legacy section {field}: {coverage[field]} / {len(headwords)} non-empty")
    print(f"Reviewed articles: {len(reviewed['entries'])}; unambiguously attached: {effective}")
    print(f"Earlier scan-checked articles: {visually_checked}")
    print(f"New first-pass page-inspected articles pending linguistic proofreading: {first_pass}")
    print(f"Reviewed articles with disputed source-page attribution: {mismatched_reviewed}")
    print(f"Remaining without reviewed article: {len(headwords) - effective}")
    print("NOTE: This script validates structure/vocalization presence, NOT linguistic correctness.")


if __name__ == "__main__":
    main()
