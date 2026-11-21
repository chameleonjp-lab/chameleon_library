#!/usr/bin/env python3
"""Build the active management views from the preserved post-PR37 recount.

Scientific ledgers, frozen drafts and past review reports are never modified.
Run only for the authorized 2026-11-22 reconciliation. A separate reviewer must
check the resulting views before their approval hashes are updated.
"""
import argparse
from collections import Counter
from datetime import datetime
from zoneinfo import ZoneInfo
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
AUDIT = "docs/research/audits/2026-11-22/post37-reconciliation/"


def load(path):
    return json.loads((ROOT / path).read_text())


def write(path, content):
    (ROOT / path).write_text(json.dumps(content, ensure_ascii=False, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proposal-recount")
    args = parser.parse_args()
    start = load(AUDIT + "start-recount-v2.json")
    proposed = load(args.proposal_recount) if args.proposal_recount else None
    gh = load(AUDIT + "github-observed.json")
    auxiliary = load(AUDIT + "start-auxiliary-counts.json")["per_batch"]
    main_sha = start["metadata"]["observed_commit"]
    main_paths = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", main_sha], cwd=ROOT, text=True).splitlines()
    triage = {b["batch"]: b for b in load(AUDIT + "all-batch-triage.json")["entries"]}
    now = datetime.now(ZoneInfo("Asia/Tokyo")).isoformat()
    q_current = {q["question_id"]: q for q in start["questions"]}
    main_chapters = {c["chapter_id"]: c for c in start["book"]["chapters"]}
    proposed_chapters = {c["chapter_id"]: c for c in proposed["book"]["chapters"]} if proposed else main_chapters
    proposed_batches = {b["batch"]: b for b in proposed["per_batch"]} if proposed else {}
    register = load("docs/research/question-register.json")
    for key in ("proposal_observation", "proposal_updated_at", "current_branch_additions"):
        register.pop(key, None)
    register.update({"observed_main": main_sha, "observed_at_jst": gh["observed_at_jst"],
                     "updated_at": now, "updated_at_jst": now, "recount_evidence": AUDIT + "start-recount-v2.json",
                     "note": "PR37/38/39を含む開始mainの原台帳150問を再計数。質問状態・科学的受入・章受入・提案・マージを分ける。過去稿は変更せずGitと監査記録に保持。"})
    if proposed:
        register["current_branch_additions"] = {"branch": "research/post37-evidence-book-20261122", "merged": False,
                                                "recount": args.proposal_recount,
                                                "question_status_changes": 0,
                                                "note": "追加根拠と本文があるが、正式質問状態と科学的受入は据え置く。"}
    for row in register["questions"]:
        q = q_current[row["question_id"]]
        row["main_status"] = q["status"]
        row["evidence_path"] = q["record_path"]
        row["proposal"] = None
        a = row.get("main_assessment", {})
        a.update({"requested_status": q["status"], "answer_record_exists": True,
                  "scientific_acceptance_completed": False, "whole_chapter_accepted": False,
                  "chapter_written": main_chapters[row["chapter_id"]]["written"],
                  "originals_reopened_in_management_audit": False,
                  "source_reading_inventory": AUDIT + "start-recount-v2.json#/sources",
                  "basis": "開始main6dcf412の正式質問レコードを再計数。以前の分野別確認を継承し、この管理監査を原著全面再読とはしない。"})
        # Replace an unstarted assessment, now that the actual B10 records merged.
        if row["owner_batch"] == "B10":
            qr = load(q["record_path"])[q["record_index"]]
            a.update({"answer_text_field_exists": True,
                      "answer_fields": [k for k in ("answer_summary", "answer", "summary") if qr.get(k)],
                      "scope_limitations": qr.get("remaining", qr.get("limitations", "種別対象票に不足を残す。")),
                      "inherited_answer_summary": qr.get("answer_summary", qr.get("answer", qr.get("summary", "正式質問票を参照。"))),
                      "claim_count": len(qr.get("claim_ids", qr.get("claims", []))),
                      "source_ids": qr.get("source_ids", qr.get("sources", [])),
                      "unresolved_ids": qr.get("unresolved_ids", qr.get("unresolved", []))})
        row["main_assessment"] = a
    write("docs/research/question-register.json", register)
    chapter_register = {"observed_main": main_sha, "updated_at_jst": now,
                        "count_method": "選択した本文だけのUnicodeコードポイント数。全空白・見出し・段落番号・根拠注・編集注・参考文献を除く。旧稿と同文複製は二重加算しない。",
                        "acceptance_criteria": "docs/research/09-chapter-acceptance.md", "chapters": []}
    for ch, c in main_chapters.items():
        qrows = [q for q in start["questions"] if q["chapter_id"] == ch]
        row = {**c, "question_status_counts": dict(Counter(q["status"] for q in qrows)),
               "question_record_count": len(qrows),
               "current_manuscript_path": c["segments"][0]["manuscript_path"] if c["segments"] else None,
               "originals_fully_confirmed": False,
               "written_passages_rechecked": c["written"],
               "source_version_note": "開始mainにマージ済みの部分稿。既存のAI確認履歴を継承し、今回の原著再読としない。" if c["written"] else "開始mainでは本文未執筆。",
               "proposal": None}
        pc = proposed_chapters[ch]
        if proposed and pc["segments"] != c["segments"]:
            row["proposal"] = {**pc, "branch": "research/post37-evidence-book-20261122", "merged": False,
                               "added_body_characters": pc["body_characters_excluding_whitespace"] - c["body_characters_excluding_whitespace"],
                               "review_evidence": AUDIT + "reviews/final-integration-recheck.md"}
        chapter_register["chapters"].append(row)
    def book_summary(data):
        book = data["book"]
        return {"chapters_planned": 30, "target_characters": 210000,
                "body_characters": book["body_characters"], "paragraphs": book["paragraph_count"],
                "chapters_written": book["chapters_with_partial_manuscripts"],
                "partially_written_chapters": [c["chapter_id"] for c in book["chapters"] if c["written"]],
                "unwritten_chapters": [c["chapter_id"] for c in book["chapters"] if not c["written"]],
                "chapters_accepted": 0, "complete_chapters_written": 0,
                "remaining_to_180000": 180000 - book["body_characters"],
                "remaining_to_210000": 210000 - book["body_characters"],
                "remaining_to_240000": 240000 - book["body_characters"],
                "state": "部分稿。章全体の受入・全書の科学的確認は未完。",
                "original_sources_fully_verified": False, "whole_book_rechecked": False,
                "chapter_register": "docs/research/chapter-register.json"}
    chapter_register["main_summary"] = book_summary(start)
    chapter_register["current_branch_summary"] = book_summary(proposed or start)
    write("docs/research/chapter-register.json", chapter_register)
    progress = load("docs/research/progress.json")
    for key in ["merge_observation", "proposal_updated_at", "proposal_observation", "previous_github_observation", "previous_observation_snapshot", "current_branch_proposal", "proposed_manuscript"]:
        progress.pop(key, None)
    progress.update({"updated_at": now, "observed_main": main_sha,
                     "main_question_status_counts": start["summary"]["question_status_counts"],
                     "main_assessment_counts": {"scientifically_accepted_questions": 0, "recorded_questions": 150},
                     "github_observation": AUDIT + "github-observed.json",
                     "previous_management_snapshot": "https://github.com/chameleonjp-lab/chameleon_library/tree/" + main_sha + "/docs/research",
                     "main_recount": AUDIT + "start-recount-v2.json",
                     "manuscript": book_summary(start),
                     "source_reading_note": "資料789件は登録行数。確認範囲を全行保存したが、原著全文読了数・独立研究数は未確定。補足・同一研究・異版を別に数える。",
                     "main_record_counts_recountable": start["summary"]["record_counts_recountable"],
                     "reported_but_not_recountable": start["summary"]["reported_but_not_recountable"],
                     "independent_study_count": None, "full_original_articles_read_to_completion": None})
    progress["reported_but_not_recountable"]["B01_searches"].update({
        "reported_count_basis": "research/archives/B01-original/original/project-state.json#/counts/search_record_groups",
        "reservation_basis": "research/batches/B01/project-state.json#/next_search_id",
        "availability_basis": "research/archives/B01-original/manifest.json"})
    base_batches = {b["batch"]: b for b in start["per_batch"]}
    for row in progress["batches"]:
        batch, b = row["batch"], base_batches[row["batch"]]
        old_counts = row["record_counts"]
        old_counts.update(b["record_counts_recountable"])
        old_counts["figures"] = auxiliary[batch].get("F", 0)
        if batch == "B01":
            old_counts["searches"] = 102
        row.update({"record_counts": old_counts, "record_counts_recountable": b["record_counts_recountable"],
                    "main_question_status_counts": b["question_status_counts"],
                    "main_entry": f"research/batches/{batch}/README.md",
                    "research_complete": False, "main_research_stage": "限定的調査・科学的受入未完",
                    "next_ids": {**row.get("next_ids", {}), **b["next_ids"]},
                    "next_ids_scope": "開始mainの現行台帳の最大値。提案追加分と採番予約は08-next-actionsを先に照合。",
                    "source_reading_audit": AUDIT + "start-recount-v2.json#/sources",
                    "proposal": None})
        prefix = f"research/batches/{batch}/"
        batch_paths = [p for p in main_paths if p.startswith(prefix)]
        row["deliverables"] = [p for p in batch_paths if "/" not in p[len(prefix):] and p.endswith((".md", ".json"))]
        row["workflow_artifacts"] = {"fixed_drafts": sum("/drafts/" in p for p in batch_paths),
                                     "reviews": sum("/reviews/" in p for p in batch_paths),
                                     "followups": sum("/followups/" in p for p in batch_paths),
                                     "count_meaning": "開始mainのファイル数。重なる分類があり合算しない。独立研究数やレビュー回数ではない。",
                                     "scope": "git ls-treeで開始mainの各batchを列挙。原物保管はarchivesに別記。"}
        row["record_counts_meaning"] = "開始mainの登録実体数。資料数・独立研究数・全文読了数を区別する。"
        row["next_action"] = triage[batch]["next_action"]
        if batch == "B01":
            row["next_ids"]["L"] = "L-B01-103"
            row["search_count_status"] = "102件は公開保管外の申告値。実ファイル再計数不可。"
        numbers = [37] if batch in ["B10", "B14", "B15", "B18", "B19"] else []
        if batch == "B19":
            numbers.append(39)
        existing = {p["number"] for p in row.get("pull_requests", [])}
        for number in numbers:
            if number not in existing:
                pr = next(p for p in gh["verified_prs"] if p["number"] == number)
                row.setdefault("pull_requests", []).append({k: pr[k] for k in ["number", "title", "state", "merged", "merged_at", "merge_commit_sha", "base", "head", "head_sha", "url"]})
        if proposed:
            pb = proposed_batches[batch]
            additions = {k: pb["record_counts_recountable"].get(k, 0) - b["record_counts_recountable"].get(k, 0) for k in ["sources", "claims", "searches", "unresolved"]}
            if any(additions.values()):
                row["proposal"] = {"branch": "research/post37-evidence-book-20261122", "merged": False,
                                   "record_additions": additions, "next_ids_after_proposal": pb["next_ids"],
                                   "scientific_acceptance": 0}
    if proposed:
        progress["current_branch_proposal"] = {"branch": "research/post37-evidence-book-20261122", "merged": False,
                                              "recount": args.proposal_recount, "summary": proposed["summary"]}
        progress["proposed_manuscript"] = book_summary(proposed)
    write("docs/research/progress.json", progress)
    print(json.dumps({"observed_main": main_sha, "questions": start["summary"]["question_status_counts"],
                      "main_characters": start["book"]["body_characters"],
                      "proposal_characters": proposed["book"]["body_characters"] if proposed else None}, ensure_ascii=False))


if __name__ == "__main__":
    main()
