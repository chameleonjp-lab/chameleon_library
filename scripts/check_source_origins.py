#!/usr/bin/env python3
"""Disambiguate PR39 B10 IDs against the exact clean 2026-11-22 start snapshot.

This dated audit intentionally does not describe later proposal branches.
Their added IDs must be compared using their own complete ledger snapshot.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess
import zipfile
from recount_post37 import doi_value, norm_title

PREFIX = "research/batches/B19/reviews/B10-parallel-20261122/"
START_MAIN = "6dcf4125033b68b701e249ffefe08ce70841f27a"


def check(root, recount):
    observed = recount["metadata"]["observed_commit"]
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root).decode().strip()
    dirty = subprocess.check_output(["git", "status", "--porcelain"], cwd=root).strip()
    if observed != START_MAIN or head != START_MAIN or dirty:
        raise ValueError("この監査は変更のない開始main " + START_MAIN + " 専用です。提案中の作業領域や別コミットには適用しません。")
    for entry in recount["input_manifest"]:
        if hashlib.sha256((root / entry["path"]).read_bytes()).hexdigest() != entry["sha256"]:
            raise ValueError("開始再集計の入力ハッシュと不一致: " + entry["path"])
    zpath = root / PREFIX / "B10-parallel-research-preserved.zip"
    old_map = json.loads((root / PREFIX / "source-counterparts.json").read_text())
    catalog = {s["source_id"]: s for s in recount["sources"]}
    tables = {}
    mappings = []
    with zipfile.ZipFile(zpath) as archive:
        for kind, filename in [("S", "sources.json"), ("C", "claims.json"), ("L", "search-log.json"), ("U", "unresolved.json")]:
            name = "research/batches/B10/" + filename
            tables[kind] = json.loads(archive.read(name))
            current = json.loads((root / name).read_text())
            current_ids = {r["id"] for r in current}
            for row in tables[kind]:
                old_id = row["id"]
                matches = []
                if kind == "S":
                    d, title = doi_value(row.get("doi")), norm_title(row.get("title"))
                    for sid, s in catalog.items():
                        matched_doi = d and d == s["normalized_doi"]
                        matched_title = title and title == norm_title(s["title"])
                        if matched_doi or matched_title:
                            matches.append({"source_id": sid, "record_path": s["record_path"],
                                            "match": "DOI" if matched_doi else "title-candidate",
                                            "publication_identifier_matches": bool(matched_doi),
                                            "edition_identity_confirmed": False})
                mappings.append({"kind": kind, "legacy_id": old_id,
                                 "legacy_qualified_id": "PR39-B10-parallel::" + old_id,
                                 "legacy_path_in_zip": name,
                                 "current_same_numeric_id": old_id if old_id in current_ids else None,
                                 "current_qualified_id": "main@" + recount["metadata"]["observed_commit"] + "::" + old_id if old_id in current_ids else None,
                                 "same_number_is_identity": False,
                                 "current_publication_candidates": matches,
                                 "assigned_new_id": None,
                                 "decision": "旧記録を出自付きで保持。資料は書誌対応候補を参照。主張・検索・未解決は今回の科学台帳へ移入しない。番号一致で自動転記しない。"})
        archived_files = len(archive.namelist())
        bad_crc = archive.testzip()
    source_map = {r["legacy_id"]: r["current_publication_candidates"] for r in mappings if r["kind"] == "S"}
    for m in mappings:
        if m["kind"] == "C":
            row = next(x for x in tables["C"] if x["id"] == m["legacy_id"])
            old_sources = sorted(set(re.findall(r"S-B10-\d{3}", json.dumps(row, ensure_ascii=False))))
            m["legacy_sources"] = [{"qualified_source": "PR39-B10-parallel::" + sid,
                                    "current_publication_candidates": source_map.get(sid, [])} for sid in old_sources]
            m["scientific_claim_equivalence_confirmed"] = False
    original_head = old_map["pr37_head"]
    old_source_bytes = subprocess.check_output(["git", "show", original_head + ":research/batches/B10/sources.json"], cwd=root)
    current_source_bytes = (root / "research/batches/B10/sources.json").read_bytes()
    same_inputs = old_source_bytes == current_source_bytes
    old_by_id = {x["bundle_source_id"]: x for x in old_map["mapping"]}
    maintained = True
    for m in mappings:
        if m["kind"] == "S":
            old_counterparts = {x["pr37_source_id"] for x in old_by_id[m["legacy_id"]]["counterparts"]}
            current_counterparts = {x["source_id"] for x in m["current_publication_candidates"] if x["source_id"].startswith("S-B10-")}
            if old_counterparts != current_counterparts:
                maintained = False
    return {"observed_main": recount["metadata"]["observed_commit"],
            "audit_scope": "変更のない開始main専用。追加追補を含む提案ブランチの衝突数ではない。",
            "zip_sha256": hashlib.sha256(zpath.read_bytes()).hexdigest(),
            "zip_files": archived_files, "zip_crc_error": bad_crc,
            "pr37_comparison_commit": original_head, "pr37_sources_unchanged_in_current_main": same_inputs,
            "previous_37_source_mapping_preserved": maintained,
            "legacy_record_counts": dict(Counter(m["kind"] for m in mappings)),
            "numeric_ids_that_exist_in_both_origins": sum(m["current_same_numeric_id"] is not None for m in mappings),
            "current_scientific_records_added_by_this_audit": 0,
            "legacy_sources_with_same_B10_publication": sum(any(c["source_id"].startswith("S-B10-") for c in m["current_publication_candidates"]) for m in mappings if m["kind"] == "S"),
            "legacy_sources_with_publication_candidate_in_any_batch": sum(bool(m["current_publication_candidates"]) for m in mappings if m["kind"] == "S"),
            "mappings": mappings,
            "limits": "DOI・題名の書誌対応は主張の一致や実験独立性の証明ではない。158.1/158.4、46/43などの科学的差は原表確認まで別票で継続。全159旧IDに出自を付け、原番号と固定稿の参照を保全した。",
            "errors": [] if archived_files == 100 and bad_crc is None and same_inputs and maintained else ["B10 preserved input/mapping mismatch"]}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo", type=Path, required=True)
    p.add_argument("--recount", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        raise SystemExit("Refusing to overwrite existing audit")
    result = check(a.repo.resolve(), json.loads(a.recount.read_text()))
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "mappings"}, ensure_ascii=False, indent=2))
    return bool(result["errors"])


if __name__ == "__main__":
    raise SystemExit(main())
