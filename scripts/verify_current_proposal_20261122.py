"""Read-only checks for this execution's counts, paragraphs, and preserved drafts.

This checks saved records and bytes. It does not establish scientific validity.
Run from any directory: python path/to/verify_current_proposal_20261122.py
"""
from pathlib import Path
from collections import Counter
import hashlib
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
AUDIT = "docs/research/audits/2026-11-22/reconciliation/"
BOOK = "research/batches/B19/followups/2026-11-22-research-to-book/"
HISTORY = "research/batches/B14/followups/2026-11-22-history-book/"
OBSERVATION = "research/batches/B15/followups/2026-11-22-observation-book/"
ENGINEERING = "research/batches/B18/followups/2026-11-22-data-recheck/"


def read(path):
    return json.loads((ROOT / path).read_text())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check():
    errors = []
    register = read("docs/research/question-register.json")
    progress = read("docs/research/progress.json")
    proposal = read(AUDIT + "proposal-recount.json")
    rows = register["questions"]
    if len(rows) != 150 or len({x["question_id"] for x in rows}) != 150:
        errors.append("question set does not contain 150 unique entries")
    main_counts = dict(Counter(x["main_status"] for x in rows))
    combined = dict(Counter(x["proposal"]["status"] if x.get("proposal") else x["main_status"] for x in rows))
    if main_counts != progress["main_question_status_counts"]:
        errors.append("main status counts differ")
    if combined != proposal["question_status_counts"]:
        errors.append("proposal status counts differ")
    totals = Counter()
    for prefix in ["sources", "claims", "searches", "unresolved"]:
        file = {"searches": "search-log.json"}.get(prefix, prefix + ".json")
        totals[prefix] += len(read("research/batches/B10/" + file))
    for prefix in [HISTORY, OBSERVATION, ENGINEERING, BOOK]:
        records = read(prefix + "records.json")
        for kind in ["sources", "claims", "searches", "unresolved"]:
            totals[kind] += len(records.get("new_" + kind, []))
    for kind, n in totals.items():
        if proposal["record_additions"][kind] != n:
            errors.append("record count differs: " + kind)
    state = read(BOOK + "manuscript-state.json")
    paragraphs = read(BOOK + "paragraph-map.json")["paragraphs"]
    per_chapter = Counter()
    for p in paragraphs:
        if hashlib.sha256(p["text"].encode()).hexdigest() != p["text_sha256"]:
            errors.append("paragraph digest: " + p["paragraph_id"])
        chars = len(re.sub(r"\s", "", p["text"]))
        if chars != p["body_characters_excluding_whitespace"]:
            errors.append("paragraph length: " + p["paragraph_id"])
        per_chapter[p["chapter_id"]] += chars
        if {"C-B14-060", "C-B14-061"} & set(p["claim_ids"]):
            errors.append("post-cutoff audit claim included in book")
    for c in state["chapters"]:
        if c.get("new_in_this_execution") and per_chapter[c["chapter_id"]] != c["body_characters_excluding_whitespace"]:
            errors.append("chapter count: " + c["chapter_id"])
    if sum(per_chapter.values()) != state["new_body_characters"]:
        errors.append("new manuscript total differs")
    if sum(c["body_characters_excluding_whitespace"] for c in state["chapters"]) != state["current_body_characters"]:
        errors.append("all manuscript total differs")
    for entry in read(BOOK + "input-manifest.json")["files"]:
        if digest(ROOT / entry["path"]) != entry["sha256"]:
            errors.append("book input changed: " + entry["path"])
    specifications = [
        (AUDIT + "drafts/manifest.json", ""),
        ("research/batches/B10/drafts/v0.1-initial/manifest.json", "research/batches/B10/drafts/v0.1-initial/"),
        (HISTORY + "drafts/v0.1-manifest.json", HISTORY + "drafts/v0.1-initial/"),
        (OBSERVATION + "drafts/v0.1-initial/manifest.json", OBSERVATION + "drafts/v0.1-initial/"),
        (ENGINEERING + "drafts/manifest.json", ENGINEERING + "drafts/v0.1-initial/"),
        (BOOK + "drafts/manifest.json", BOOK + "drafts/v0.1-initial/"),
        (HISTORY + "drafts/pre-collision-current-manifest.json", HISTORY + "drafts/pre-collision-current/"),
        (OBSERVATION + "drafts/pre-collision-current/manifest.json", OBSERVATION + "drafts/pre-collision-current/"),
        (BOOK + "drafts/pre-collision-current/manifest.json", BOOK + "drafts/pre-collision-current/"),
    ]
    fixed_counts = []
    for manifest, base in specifications:
        entries = read(manifest)["files"]
        for e in entries:
            path = ROOT / base / e["path"]
            if not path.is_file() or digest(path) != e["sha256"]:
                errors.append("preserved draft changed: " + str(path.relative_to(ROOT)))
        fixed_counts.append({"manifest": manifest, "files": len(entries)})
    main = register["observed_main"]
    changed = subprocess.check_output(["git", "diff", "--name-only", main], cwd=ROOT).decode().splitlines()
    protected_changes = [p for p in changed if p.startswith("research/")]
    if protected_changes:
        errors.extend("main research changed: " + p for p in protected_changes)
    return {"observed_main": main, "questions": len(rows), "main_status_counts": main_counts,
            "combined_status_counts": combined, "own_record_additions": dict(totals),
            "new_body_characters": state["new_body_characters"],
            "current_body_characters": state["current_body_characters"],
            "new_paragraphs": len(paragraphs), "all_paragraphs": state["current_paragraphs"],
            "fixed_sets": fixed_counts, "fixed_files": sum(x["files"] for x in fixed_counts),
            "changed_existing_main_research_files": protected_changes,
            "errors": errors, "scientific_acceptance_inferred": False,
            "limit": "Saved record counts, paragraph text, input hashes, frozen bytes, and main research preservation only."}


if __name__ == "__main__":
    result = check()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(bool(result["errors"]))
