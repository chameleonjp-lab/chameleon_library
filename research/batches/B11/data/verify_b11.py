#!/usr/bin/env python3
"""Check traceable B11 invariants; success is not historical/scientific proof."""
from pathlib import Path
import hashlib
import json
import re
import sys

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[2]


def read(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run():
    checks = []

    def check(label, condition, detail=None):
        checks.append({"check": label, "passed": bool(condition), "detail": detail})

    tables = {k: read(v) for k, v in {
        "S": "sources.json", "C": "claims.json", "Q": "questions.json",
        "U": "unresolved.json", "L": "search-log.json", "M": "study-comparisons.json",
        "H": "history-records.json", "F": "figure-designs.json"}.items()}
    ids = [r["id"] for rows in tables.values() for r in rows]
    check("現行の記録番号が一意", len(ids) == len(set(ids)))
    source_ids = {r["id"] for r in tables["S"]}
    claim_ids = {r["id"] for r in tables["C"]}
    unresolved_ids = {r["id"] for r in tables["U"]}
    questions = {r["id"] for r in tables["Q"]}
    outline = (ROOT / "docs/research/01-book-outline.md").read_text()
    canonical = dict(re.findall(r"\| (Q(?:21|22)-\d\d) \| (.*?) \|", outline))
    check("正式10問の文言と対象が正本に一致", len(canonical) == 10 and
          {q["id"]: q["title"] for q in tables["Q"]} == canonical)
    check("Qの根拠と未解決が存在", all(
        set(q["claim_ids"]) <= claim_ids and set(q["source_ids"]) <= source_ids and
        set(q["unresolved_ids"]) <= unresolved_ids and q["claim_ids"] and q["answer"]
        for q in tables["Q"]))
    check("全Cに資料・問い・位置・制限がある", all(
        set(c["sources"]) <= source_ids and c["sources"] and set(c["q_ids"]) <= questions
        and c["exact_locations"] and c["limitations"] and c["sample_by_source"]
        for c in tables["C"]))
    check("全Cを重要主張としてレビュー対象にした", all(
        c["importance"] == "重要" and c["independent_review"]["human_peer_review"] is False
        for c in tables["C"]))
    check("Sに閲覧範囲・URL・不足・締切がある", all(
        s["range"] and s["url"].startswith("https://") and s["limitations"] and s["unread_scope"]
        and s["publication_cutoff"] == "2026-11-20" for s in tables["S"]))
    s = {r["id"]: r for r in tables["S"]}
    check("Thomasは原画像未読のまま保持", s["S-B11-019"]["image_check"] == [] and
          "未閲覧" in s["S-B11-019"]["range"] and
          next(q for q in tables["Q"] if q["id"] == "Q22-01")["status"] == "調査中")
    check("Louvre版画目録を画像読了にしない", s["S-B11-014"]["image_check"] == [] and
          s["S-B11-014"]["access"] == "所蔵目録のみ")
    check("Alciato1566の扉・p61と1531未見図を区別", len(s["S-B11-010"]["image_check"]) == 2
          and s["S-B11-009"]["image_check"] == [])
    check("Perraultの個体は1で試行は不明", s["S-B11-012"]["sample"]["animals"] == 1 and
          s["S-B11-012"]["sample"]["colour_trials"] is None and
          s["S-B11-012"]["sample"]["feeding_trials"] is None)
    check("歴史的資料に現代T番号を割り当てない", all(
        not row["taxon_ids"] for row in tables["S"] if row["id"] not in
        {"S-B11-015", "S-B11-016", "S-B11-017", "S-B11-018"}))
    fixed = json.loads((ROOT / "research/batches/B00/species-index.json").read_text())
    taxa = {r["id"]: r["scientific_name"] for r in fixed["records"]}
    check("固定分類241種12属を保持", len(taxa) == 241 and len(fixed["genus_counts"]) == 12 and
          set(taxa) == {f"T{i:04}" for i in range(1, 242)})
    check("現代比較の種番号の対応", taxa["T0103"] == "Chamaeleo calyptratus" and
          taxa["T0104"] == "Chamaeleo chamaeleon" and taxa["T0127"] == "Furcifer pardalis")
    reuse = read("data/cross-batch-reuse.json")
    check("現代4原著は既存研究の再利用を明記", len(reuse) == 4 and all(r["prior_ids"] for r in reuse))
    derived = read("data/derived-checks.json")["checks"]
    check("条件ごとの自作の足し算が一致", all(sum(r["terms"]) == r["sum"] for r in derived))
    check("旧名7群の高速度撮影28個体", len(s["S-B11-018"]["sample"]["counts_by_original_name"]) == 7
          and sum(s["S-B11-018"]["sample"]["counts_by_original_name"].values()) == 28)
    audit = read("input-audit.json")
    changed = [r["path"] for r in audit["inputs"] if sha(ROOT / r["path"]) != r["sha256"]]
    check("読み始めた入力ファイルは変更されていない", not changed, changed)
    handoff = read("handoff.json")
    mappings = {"sources": "S", "claims": "C", "questions": "Q", "searches": "L",
                "unresolved": "U", "comparisons": "M", "histories": "H", "figures": "F"}
    check("引継ぎの件数が現行台帳と一致", all(
        handoff["counts"][key] == len(tables[prefix]) for key, prefix in mappings.items()))
    future = {"source": "S", "claim": "C", "search": "L", "unresolved": "U",
              "comparison": "M", "history": "H"}
    check("次の番号が現行最大値の次", all(handoff["next_ids"][key] ==
        f"{prefix}-B11-{max(int(r['id'].rsplit('-',1)[1]) for r in tables[prefix])+1:03}"
        for key, prefix in future.items()))
    prohibited = [str(p.relative_to(HERE)) for p in HERE.rglob("*") if p.is_file() and p.suffix.lower()
                  in {".pdf", ".png", ".jpg", ".jpeg", ".zip", ".xml", ".tif", ".jp2"}]
    check("原本画像・PDF・原著XMLをバッチへ複製しない", not prohibited, prohibited)
    manifest = HERE / "drafts/v0.1-initial/manifest.json"
    if manifest.exists():
        frozen = json.loads(manifest.read_text())
        mismatches = [row["path"] for row in frozen["files"]
                      if sha(manifest.parent / row["path"]) != row["sha256"]]
        check("初稿固定の全ファイルSHA256が一致", not mismatches and
              frozen["file_count"] == len(frozen["files"]),
              {"files": len(frozen["files"]), "mismatches": mismatches})
    else:
        checks.append({"check": "初稿固定", "passed": None, "detail": "固定前。固定後に再実行する。"})
    coverage_path = HERE / "reviews/independent-root-claim-coverage.json"
    if coverage_path.exists():
        coverage = json.loads(coverage_path.read_text())
        covered_ids = [row["claim_id"] for row in coverage]
        check("独立AIレビューが全重要主張を一度ずつ含む",
              len(covered_ids) == len(set(covered_ids)) and
              set(covered_ids) == {row["id"] for row in tables["C"]
                                   if row["importance"] == "重要"})
    response_path = HERE / "reviews/author-response.json"
    if response_path.exists():
        response = json.loads(response_path.read_text())
        review_changes = [row["path"] for row in response["protected_review_hashes"]
                          if sha(HERE / row["path"]) != row["sha256"]]
        check("既存の独立レビューは作成者が変更していない",
              not review_changes, review_changes)
    errors = [x for x in checks if x["passed"] is False]
    return {"status": "pass_with_limits" if not errors else "fail", "checks": checks,
            "counts": {k: len(v) for k, v in tables.items()},
            "errors": len(errors), "scientific_validation": False,
            "limit": "参照・範囲・数量・保存状態の検査。史料解釈の正しさと調査完了を意味しない。"}


if __name__ == "__main__":
    result = run()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(1 if result["errors"] else 0)
