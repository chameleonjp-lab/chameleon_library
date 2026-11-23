#!/usr/bin/env python3
"""Read the canonical ledgers and selected prose; never infer scientific acceptance.

The repository supplied by --repo is an explicit snapshot/worktree. Outputs are
new audit files, never replacements of the scientific ledgers or prior audits.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from datetime import datetime
from zoneinfo import ZoneInfo
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote
from validate_research import Validator, next_identifier
from acceptance_decisions import load_question_decisions, DECISION_PATH

READING_FIELDS = (
    "access_level", "access", "read_scope", "access_scope", "access_category",
    "verified_scope", "locations_read", "read_locations", "range", "exact_locations",
    "read_sections", "unread_scope", "unread_sections", "limitations", "limits",
    "date_checked", "accessed_at", "access_records", "reading_history", "access_history",
)
KINDS = {"S": "sources", "C": "claims", "L": "searches", "U": "unresolved"}
BASE_BOOK = "research/batches/B19/followups/2026-11-22-research-to-book/"
BOOK_ADDITIONS = "docs/research/current-manuscript-additions.json"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def norm_title(value):
    return re.sub(r"[^\w]", "", str(value).casefold())


def doi_value(value):
    if not isinstance(value, str):
        return None
    value = unquote(value).strip().removeprefix("https://doi.org/").removeprefix("http://dx.doi.org/")
    if re.fullmatch(r"10\.\d{4,9}/\S+", value):
        return value.rstrip(".,;").casefold()
    return None


def row_at(v, location):
    data = v.documents[location["path"]]
    if location.get("section"):
        data = data[location["section"]]
    return data[location["index"]]


def prose_blocks(text):
    # Older CH07--10 maps identify paragraphs by opening rather than full text.
    # Match those openings to actual non-heading Markdown blocks.
    return [b.strip() for b in re.split(r"\n\s*\n", text)
            if b.strip() and not b.lstrip().startswith(("#", ">", "|", "<!--"))]


def inspect_book(root, docs, ids):
    state = docs[BASE_BOOK + "manuscript-state.json"]
    specs = []
    for chapter in state["chapters"]:
        if chapter.get("written"):
            paragraph_map = chapter.get("paragraph_map", BASE_BOOK + "paragraph-map.json")
            if "/" not in paragraph_map:
                paragraph_map = BASE_BOOK + paragraph_map
            specs.append({"chapter_id": chapter["chapter_id"],
                          "manuscript_path": chapter["manuscript_path"],
                          "paragraph_map": paragraph_map,
                          "origin": "merged-through-PR37", "selected": True})
    selection = docs.get(BOOK_ADDITIONS, {})
    specs.extend(x for x in selection.get("segments", []) if x.get("selected"))
    result, references, inputs, errors = [], [], set(), []
    replace_old, replace_new, excluded = {}, {}, []
    for replacement in selection.get("replacements", []):
        old, new = replacement.get("old_paragraph_id"), replacement.get("new_paragraph_id")
        if not old or not new or old == new or old in replace_old or new in replace_new:
            errors.append("invalid or duplicate paragraph replacement: " + str(replacement))
            continue
        replace_old[old], replace_new[new] = new, old
    seen_ids, seen_segments = set(), set()
    for spec in specs:
        ch, path, map_path = spec["chapter_id"], spec["manuscript_path"], spec["paragraph_map"]
        key = (ch, path, map_path)
        if key in seen_segments:
            errors.append("duplicate selected segment: " + str(key))
            continue
        seen_segments.add(key)
        inputs.update((path, map_path))
        text = (root / path).read_text()
        mapping = docs[map_path]
        rows = mapping if isinstance(mapping, list) else mapping["paragraphs"]
        blocks, n, chars = prose_blocks(text), 0, 0
        for row in rows:
            if row.get("chapter_id", ch) != ch:
                continue
            pid = row["paragraph_id"]
            if pid in seen_ids:
                errors.append("duplicate paragraph id: " + pid)
            seen_ids.add(pid)
            body = row.get("text")
            if body is None:
                matches = [b for b in blocks if b.startswith(row["opening"])]
                if len(matches) != 1:
                    errors.append("nonunique paragraph opening: " + pid)
                    continue
                body = matches[0]
            if body not in text:
                errors.append("paragraph not in manuscript: " + pid)
            sha = digest(body.encode())
            if row.get("text_sha256") and row["text_sha256"] != sha:
                errors.append("paragraph hash mismatch: " + pid)
            size = len(re.sub(r"\s", "", body))
            declared = row.get("body_characters_excluding_whitespace", row.get("body_chars_excluding_whitespace"))
            if declared is not None and size != declared:
                errors.append("paragraph size mismatch: " + pid)
            refs = list(row.get("claim_ids", [])) + list(row.get("source_ids", []))
            for rid in refs:
                if rid not in ids:
                    errors.append("undefined paragraph reference: " + pid + " " + rid)
            if not row.get("claim_ids") or not row.get("source_ids"):
                errors.append("paragraph lacks claim/source map: " + pid)
            reference = {"paragraph_id": pid, "chapter_id": ch, "manuscript_path": path,
                         "paragraph_map": map_path, "text_sha256": sha,
                         "body_characters_excluding_whitespace": size,
                         "claim_ids": row.get("claim_ids", []), "source_ids": row.get("source_ids", []),
                         "origin": spec["origin"]}
            if pid in replace_new:
                reference["replaces_paragraph_id"] = replace_new[pid]
                if row.get("replaces_paragraph_id") != replace_new[pid]:
                    errors.append("replacement map disagrees with selected paragraph: " + pid)
            elif row.get("replaces_paragraph_id"):
                errors.append("unselected paragraph replacement: " + pid)
            if pid in replace_old:
                excluded.append({**reference, "replaced_by_paragraph_id": replace_old[pid],
                                 "reason": "旧稿は保持し、明示選択した修正段落へ置換。本文字数に二重加算しない。"})
                continue
            references.append(reference)
            n += 1
            chars += size
        result.append({**spec, "paragraphs": n, "body_characters_excluding_whitespace": chars})
    selected_by_id = {r["paragraph_id"]: r for r in references}
    excluded_by_id = {r["paragraph_id"]: r for r in excluded}
    all_by_id = {**selected_by_id, **excluded_by_id}
    for old, new in replace_old.items():
        if old not in excluded_by_id:
            errors.append("replacement original missing: " + old)
        if new not in all_by_id:
            errors.append("replacement target missing: " + new)
        elif old in excluded_by_id and excluded_by_id[old]["chapter_id"] != all_by_id[new]["chapter_id"]:
            errors.append("replacement changes chapter: " + old + " -> " + new)
        trail, cursor = set(), old
        while cursor in replace_old:
            if cursor in trail:
                errors.append("replacement cycle: " + old)
                break
            trail.add(cursor)
            cursor = replace_old[cursor]
    chapters = []
    for chapter in state["chapters"]:
        ch = chapter["chapter_id"]
        segments = [s for s in result if s["chapter_id"] == ch]
        chapters.append({"chapter_id": ch, "planned_title": chapter["planned_title"],
                         "written": bool(segments), "state": "部分稿" if segments else "未執筆",
                         "paragraphs": sum(s["paragraphs"] for s in segments),
                         "body_characters_excluding_whitespace": sum(s["body_characters_excluding_whitespace"] for s in segments),
                         "segments": segments, "whole_chapter_accepted": False,
                         "complete_chapter_written": False})
    return {"chapters": chapters, "segments": result, "paragraphs": references,
            "excluded_replaced_paragraphs": excluded,
            "body_characters": sum(c["body_characters_excluding_whitespace"] for c in chapters),
            "paragraph_count": len(references), "chapters_with_partial_manuscripts": sum(c["written"] for c in chapters),
            "whole_chapters_accepted": 0, "errors": errors}, inputs


def audit(root):
    v = Validator(root, "docs/research/validation-policy.json")
    v.read_files()
    v.check_questions()
    v.check_archives()
    v.collect_records()
    locations = {**v.archive_ids, **v.ids}
    records = {rid: row_at(v, loc) for rid, loc in locations.items()}
    files = {loc["path"] for loc in locations.values()}
    counts = Counter()
    by_batch = defaultdict(Counter)
    for rid in records:
        if re.fullmatch(r"[SCLU]-B\d\d-\d+", rid):
            prefix, batch, _ = rid.split("-")
            counts[KINDS[prefix]] += 1
            by_batch[batch][KINDS[prefix]] += 1
    sources = []
    for rid, row in records.items():
        if not rid.startswith("S-"):
            continue
        sources.append({"source_id": rid, "record_path": locations[rid]["path"],
                        "record_pointer": ("/" + locations[rid]["section"] if locations[rid].get("section") else "") + "/" + str(locations[rid]["index"]),
                        "title": row.get("title"), "authors": row.get("authors"), "year": row.get("year"),
                        "doi": row.get("doi"), "normalized_doi": doi_value(row.get("doi")),
                        "urls": row.get("urls", [row["url"]] if row.get("url") else []),
                        "source_type": row.get("source_type", row.get("type", row.get("kind"))),
                        "recorded_reading": {k: row[k] for k in READING_FIELDS if k in row},
                        "edition_or_version": {k: row[k] for k in ("version", "edition", "publication_version", "read_version", "edition_date") if k in row},
                        "existing_relationships": {k: row[k] for k in ("same_work_as", "canonical_source_id", "same_source_as", "duplicate_of", "cross_batch_source_ids", "study_group", "study_id", "study_group_id", "prior_ids", "same_study_note", "independence", "source_relationships") if k in row},
                        "reopened_by_this_audit": False})
    questions = []
    for rid in sorted(v.questions):
        row, loc = records[rid], locations[rid]
        ch = int(rid[1:3])
        batch = next(b for b, chapters in v.policy["batch_chapters"].items() if ch in chapters and b != "B19")
        questions.append({"question_id": rid, "chapter_id": f"CH{ch:02}", "owner_batch": batch,
                          "question_text": v.question_text[rid], "status": row["status"],
                          "record_path": loc["path"], "record_index": loc["index"],
                          "answer_record_exists": True,
                          "scientific_acceptance_completed": False,
                          "acceptance_basis": "既存記録の受入未完を継承。状態の存在・マージ・機械検査から受入を推定しない。"})
    unresolved = []
    for rid, row in sorted(records.items()):
        if rid.startswith("U-"):
            unresolved.append({"unresolved_id": rid, "record_path": locations[rid]["path"],
                               "recorded_status": row.get("status", row.get("state")),
                               "topic": next((row[k] for k in ("topic", "title", "subject", "question", "issue", "description", "summary") if row.get(k)), None),
                               "next_action": next((row[k] for k in ("next", "next_action", "next_actions", "next_step", "next_search", "action", "required_evidence", "required_material") if row.get(k)), None),
                               "not_closed_by_management_audit": True})
    issue_updates = []
    for path, rows, kind, batch in v.tables:
        if kind == "followup":
            for update in rows[0].get("issue_updates", []):
                issue_updates.append({"batch": batch, "record_path": path, "update": update})
    doi_groups, title_groups = defaultdict(list), defaultdict(list)
    for row in sources:
        if row["normalized_doi"]:
            doi_groups[row["normalized_doi"]].append(row["source_id"])
        if norm_title(row["title"]):
            title_groups[(norm_title(row["title"]), str(row["year"]))].append(row["source_id"])
    duplicates = {"same_doi_groups": [{"doi": doi, "source_ids": sorted(ids), "canonical_lookup_candidate": min(ids),
                                      "decision": "同じDOIを指す資料番号。版・補足・同じデータとの関係は別途確認し、独立研究数へ重ねて加算しない。旧IDを改番しない。"}
                                     for doi, ids in sorted(doi_groups.items()) if len(ids) > 1],
                  "same_title_and_year_candidates": [{"normalized_title": key[0], "year": key[1], "source_ids": sorted(ids),
                                                       "decision": "書誌候補。異版・異訳・版年を個別に確かめるまで自動統合しない。"}
                                                      for key, ids in sorted(title_groups.items()) if len(ids) > 1],
                  "independent_study_count": None,
                  "full_original_articles_read_to_completion": None,
                  "reason": "資料登録、同一出版物、同一実験、原著全体の読了は別。該当節閲覧や同DOI数から全書の読了数・独立研究数を推計しない。"}
    book, book_inputs = inspect_book(root, v.documents, locations)
    decisions = load_question_decisions(root, book['paragraphs'], questions)
    for question in questions:
        decision = decisions.get(question['question_id'])
        if decision:
            question['historical_answer_status'] = question['status']
            question['status'] = decision['answer_status']
            question['scientific_acceptance_completed'] = decision['scientific_acceptance_completed']
            question['acceptance_basis'] = decision.get('acceptance_scope', '明示した現行審査記録を参照。')
            question['decision_path'] = DECISION_PATH
    accepted_questions = sum(q['scientific_acceptance_completed'] for q in questions)
    files.update(book_inputs)
    files.update(["docs/research/01-book-outline.md", "docs/research/validation-policy.json", BASE_BOOK + "manuscript-state.json"])
    files.update(["research/archives/B01-original/original/project-state.json", "research/batches/B01/project-state.json"])
    if BOOK_ADDITIONS in v.documents:
        files.add(BOOK_ADDITIONS)
    if decisions:
        files.add(DECISION_PATH)
    per_batch = []
    for batch in sorted(v.policy["batch_chapters"]):
        ids = [rid for rid in records if re.match(r"[SCLU]-" + batch + r"-", rid)]
        rows = [q for q in questions if q["owner_batch"] == batch]
        candidates = {p: next_identifier(p, batch, ids) for p in KINDS}
        candidate_notes = {}
        if batch == "B01":
            # These legacy searches are not in the public archive. Never recycle
            # L001 just because the available record array is empty.
            next_number = max(103, int(candidates["L"].rsplit("-", 1)[1]))
            candidates["L"] = f"L-B01-{next_number:03}"
            candidate_notes["L"] = "旧管理記録の非公開102件を予約し、公開追補の最大番号も含めて次番号を計算する。旧1〜102は再利用しない。"
        per_batch.append({"batch": batch, "record_counts_recountable": dict(by_batch[batch]),
                          "question_status_counts": dict(Counter(q["status"] for q in rows)),
                          "next_ids": candidates, "next_id_limitations": candidate_notes,
                          "unresolved_ids": [u["unresolved_id"] for u in unresolved if u["unresolved_id"].startswith("U-" + batch + "-")],
                          "scientific_acceptance": sum(q['scientific_acceptance_completed'] for q in rows)})
    # B01's 102 search rows are not distributed; a saved declaration cannot be recounted.
    missing = {"B01_searches": {"reported_count": 102, "recountable_rows": 0,
                                "basis": "research/archives/B01-original/manifest.json",
                                "reported_count_basis": "research/archives/B01-original/original/project-state.json#/counts/search_record_groups",
                                "reservation_basis": "research/batches/B01/project-state.json#/next_search_id",
                                "availability_basis": "research/archives/B01-original/manifest.json（検索台帳は非公開）",
                                "note": "非公開の元検索台帳の報告値。実ファイル再集計の合計に加算しない。"}}
    main = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root).decode().strip()
    dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=root).strip())
    return {"metadata": {"observed_commit": main, "audited_at_jst": datetime.now(ZoneInfo("Asia/Tokyo")).isoformat(),
                          "worktree_dirty": dirty,
                          "snapshot_kind": "working-tree-proposal" if dirty else "committed-snapshot",
                          "commit_scope_note": "変更を含む作業領域ではobserved_commitは基点であり、全入力内容はinput_manifestのSHA256で固定する。",
                          "repository": "chameleonjp-lab/chameleon_library", "edition_cutoff": "2026-11-20",
                          "script_sha256": digest(Path(__file__).read_bytes()),
                          "method": "SHA確認済み元台帳＋標準台帳＋現行followupsの正式配列を読む。固定稿・レビュー・ZIP内資料・台帳ビューを除外。本文は選択した正本と段落対応だけを計数。"},
            "summary": {"question_count": len(questions), "question_status_counts": dict(Counter(q["status"] for q in questions)),
                        "scientifically_accepted_questions": accepted_questions, "record_counts_recountable": dict(counts),
                        "reported_but_not_recountable": missing,
                        "independent_study_count": None, "full_original_articles_read_to_completion": None,
                        "manuscript_characters": book["body_characters"], "manuscript_paragraphs": book["paragraph_count"],
                        "partially_written_chapters": book["chapters_with_partial_manuscripts"], "whole_chapters_accepted": 0},
            "per_batch": per_batch, "questions": questions, "sources": sources,
            "unresolved": unresolved, "issue_updates": issue_updates,
            "duplicates": duplicates, "book": book,
            "input_manifest": [{"path": p, "sha256": digest((root / p).read_bytes())} for p in sorted(files)],
            "errors": [x for x in v.issues if x["severity"] == "error"] + book["errors"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise SystemExit("Refusing to overwrite a saved audit: " + str(args.output))
    data = audit(args.repo.resolve())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"summary": data["summary"], "errors": data["errors"],
                      "same_doi_groups": len(data["duplicates"]["same_doi_groups"]),
                      "output": str(args.output)}, ensure_ascii=False, indent=2))
    return bool(data["errors"])


if __name__ == "__main__":
    raise SystemExit(main())
