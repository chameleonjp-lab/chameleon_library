#!/usr/bin/env python3
"""Offline structural checks; success never means the research is complete.

Python 3.10+ and Git are sufficient. No third-party package or network access.
By default, this command only reads files and prints a summary. Historical
verification.json files are never regenerated or overwritten.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import fnmatch
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import tarfile
from urllib.parse import unquote, urlsplit


TABLES = {"S": "sources.json", "C": "claims.json", "L": "search-log.json",
          "U": "unresolved.json", "F": "figure-designs.json", "M": "study-comparisons.json",
          "H": "history-records.json", "Q": "questions.json"}
COUNTS = {"sources": "S", "claims": "C", "searches": "L", "search_records": "L", "unresolved": "U",
          "figures": "F", "comparisons": "M", "histories": "H", "questions": "Q"}
ADDITIONS = {"new_sources": "S", "new_claims": "C", "new_searches": "L",
             "new_unresolved": "U", "new_figures": "F", "new_comparisons": "M",
             "new_history_records": "H", "search_records": "L"}
NEXT_PREFIXES = {"source": "S", "claim": "C", "search": "L", "unresolved": "U",
                 "figure": "F", "comparison": "M", "history": "H"}
RECORD_ID = re.compile(r"([SCLUFMH])-(B\d{2}(?:-\d{2})*)-(\d{3,})\Z")
CHAPTER_FIGURE_ID = re.compile(r"F-CH(\d{2})-(\d{2,})\Z")
ID_IN_TEXT = re.compile(r"(?<![\w-])(?:[SCLUFMH]-B\d{2}(?:-\d{2})*-\d{3,}|F-CH\d{2}-\d{2,}|T\d{4,}|Q\d{2}[-_]\d{2})(?![\w-])")
QUESTION_ID = re.compile(r"Q\d{2}-\d{2}\Z")
QUESTION_STATES = {"未着手", "調査中", "回答あり", "限定的回答", "調べても不明", "確認待ち"}


def strict_json(text):
    def object_pairs(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate JSON key: " + key)
            result[key] = value
        return result

    def invalid_constant(value):
        raise ValueError("non-JSON numeric constant: " + value)

    return json.loads(text, object_pairs_hook=object_pairs, parse_constant=invalid_constant)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def next_identifier(prefix, batch, identifiers, chapter=None):
    start = f"F-CH{chapter:02}-" if chapter is not None else f"{prefix}-{batch}-"
    numbers = [int(value[len(start):]) for value in identifiers
               if value.startswith(start) and value[len(start):].isdigit()]
    width = 2 if chapter is not None else 3
    return start + f"{max(numbers, default=0) + 1:0{width}}"


def without_code_blocks(text):
    lines, fence = [], None
    for line in text.splitlines(keepends=True):
        match = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
        if match:
            marker = match.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            lines.append("\n" if line.endswith("\n") else "")
        else:
            lines.append(line if fence is None else ("\n" if line.endswith("\n") else ""))
    return "".join(lines)


def markdown_links(text):
    """Ordinary inline and reference-definition links, outside fenced examples."""
    text = without_code_blocks(text)
    for match in re.finditer(r"!?\[[^\]\n]*\]\(", text):
        start, cursor, depth = match.end(), match.end(), 1
        while cursor < len(text) and depth:
            if text[cursor] == "\\":
                cursor += 2
                continue
            if text[cursor] == "(":
                depth += 1
            elif text[cursor] == ")":
                depth -= 1
            cursor += 1
        if depth:
            continue
        inside = text[start:cursor - 1].strip()
        target = inside[1:inside.find(">")] if inside.startswith("<") and ">" in inside else re.split(r"\s+[\"']", inside, 1)[0]
        yield target, text.count("\n", 0, match.start()) + 1
    # A footnote definition contains prose, not a reference-link destination.
    # Inline links inside that prose have already been handled above.
    for match in re.finditer(r"^\s{0,3}\[(?!\^)[^\]\n]+\]:\s*(<[^>]+>|\S+)", text, re.MULTILINE):
        yield match.group(1).strip("<>"), text.count("\n", 0, match.start()) + 1


def markdown_anchors(text):
    counts, anchors = Counter(), set()
    for line in without_code_blocks(text).splitlines():
        heading = re.match(r"^ {0,3}#{1,6}\s+(.+?)(?:\s+#+)?\s*$", line)
        if heading:
            title = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", heading.group(1))
            slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
            anchors.add(slug if not counts[slug] else f"{slug}-{counts[slug]}")
            counts[slug] += 1
    anchors.update(re.findall(r"\b(?:id|name)=[\"']([^\"']+)[\"']", text))
    return anchors


class Validator:
    def __init__(self, root, policy_path):
        self.root = root.resolve()
        self.policy_path = policy_path
        self.policy = strict_json((self.root / policy_path).read_text(encoding="utf-8"))
        self.issues = []
        self.documents = {}
        self.texts = {}
        self.ids = {}
        self.archive_ids = {}
        self.archive_question_states = {}
        self.archives = {}
        self.batches = {}
        self.tables = []
        self.unverifiable = defaultdict(list)
        self.stats = Counter()
        self.paths = self.inventory()

    def issue(self, severity, code, path, message, **detail):
        item = {"severity": severity, "code": code, "path": path, "message": message}
        if detail:
            item["detail"] = detail
        self.issues.append(item)

    def inventory(self):
        completed = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"], cwd=self.root, capture_output=True)
        if completed.returncode == 0:
            return sorted(set(p.decode("utf-8") for p in completed.stdout.split(b"\0") if p))
        self.issue("warning", "git_inventory_unavailable", "", "Git管理対象を取得できないため、作業フォルダの実ファイルを走査します。")
        return sorted(p.relative_to(self.root).as_posix() for p in self.root.rglob("*")
                      if p.is_file() and not {".git", "__pycache__"}.intersection(p.parts))

    def historical_reason(self, path):
        for rule in self.policy.get("historical_paths", []):
            if fnmatch.fnmatchcase(path, rule["pattern"]):
                return rule["reason"]
        return None

    def read_files(self):
        for path in self.paths:
            if Path(path).suffix.lower() not in {".json", ".md"} or not (self.root / path).is_file():
                continue
            try:
                self.texts[path] = (self.root / path).read_text(encoding="utf-8")
                if path.endswith(".json"):
                    self.stats["json_files"] += 1
                    self.documents[path] = strict_json(self.texts[path])
            except (UnicodeError, OSError, ValueError) as error:
                self.issue("error", "invalid_json" if path.endswith(".json") else "unreadable_text", path, str(error))

    def check_questions(self):
        path = self.policy.get("outline_path", "docs/research/01-book-outline.md")
        rows = re.findall(r"^\|\s*(Q\d{2}-\d{2})\s*\|", self.texts.get(path, ""), re.MULTILINE)
        self.questions = set(rows)
        self.question_text = dict(re.findall(r"^\|\s*(Q\d{2}-\d{2})\s*\|\s*(.*?)\s*\|\s*$", self.texts.get(path, ""), re.MULTILINE))
        self.stats["outline_questions"] = len(rows)
        expected = self.policy.get("expected_question_count", 150)
        if len(rows) != expected or len(rows) != len(self.questions):
            self.issue("error", "question_registry_mismatch", path, "目次の質問件数または番号の一意性が一致しません。", expected=expected, actual=len(rows), unique=len(self.questions))
        for question in self.questions:
            chapter, number = map(int, question[1:].split("-"))
            if not 1 <= chapter <= 30 or number < 1:
                self.issue("error", "invalid_question", path, "目次の質問番号が範囲外です。", question=question)

    def register_rows(self, path, rows, prefix, batch, section=None):
        if not isinstance(rows, list):
            self.issue("error", "invalid_record_shape", path, "台帳の記録は配列である必要があります。", section=section)
            return []
        valid = []
        for index, row in enumerate(rows):
            if not isinstance(row, dict):
                self.issue("error", "invalid_record_shape", path, "記録はオブジェクトである必要があります。", index=index, section=section)
                continue
            record_id = row.get("id", row.get("q_id") if prefix == "Q" else None)
            location = {"path": path, "index": index, "section": section}
            if prefix == "Q":
                okay = isinstance(record_id, str) and QUESTION_ID.fullmatch(record_id) and record_id in self.questions
            elif prefix == "F" and isinstance(record_id, str) and (figure := CHAPTER_FIGURE_ID.fullmatch(record_id)):
                chapter = int(figure.group(1))
                if chapter not in self.policy.get("batch_chapters", {}).get(batch, []):
                    self.issue("error", "figure_outside_batch", path, "図表IDの掲載章が担当範囲外です。", id=record_id, batch=batch, chapter=chapter)
                    continue
                okay = int(figure.group(2)) > 0
            else:
                match = RECORD_ID.fullmatch(record_id) if isinstance(record_id, str) else None
                okay = match and match.group(1) == prefix and match.group(2) == batch and int(match.group(3)) > 0
            if not okay:
                self.issue("error", "invalid_question" if prefix == "Q" else "invalid_id", path, "記録の番号が書式・担当範囲と一致しません。", id=record_id, index=index, section=section)
                continue
            if record_id in self.ids:
                self.issue("error", "duplicate_id", path, "現行の台帳で同じIDを再定義しています。", id=record_id, first=self.ids[record_id], second=location)
            elif record_id in self.archive_ids:
                self.issue("error", "duplicate_id", path, "SHA確認済みの元台帳にあるIDを新規発行しています。", id=record_id, first=self.archive_ids[record_id], second=location)
            else:
                self.ids[record_id] = location
            if prefix == "Q" and row.get("status") not in QUESTION_STATES:
                self.issue("error", "invalid_question_status", path, "質問の状態が定義された値ではありません。", id=record_id, status=row.get("status"))
            valid.append(row)
            self.stats["record_definitions"] += 1
        self.tables.append((path, valid, prefix, batch))
        return valid

    def check_archives(self):
        """Trust only explicitly catalogued original records with verified bytes."""
        configured = self.policy.get("archive_catalogs", [])
        known_manifests = {item["manifest"] for item in configured}
        for path in self.paths:
            if re.fullmatch(r"research/archives/[^/]+/manifest\.json", path) and path not in known_manifests:
                self.issue("error", "unregistered_archive", path, "新しい原物保管庫を検査方針へ登録してください。")
        for config in configured:
            batch, path = config["batch"], config["manifest"]
            manifest = self.documents.get(path)
            start_errors = sum(item["severity"] == "error" for item in self.issues)
            self.archives[batch] = {"manifest": path, "verified": False, "catalog_counts": {}}
            if path not in self.texts or sha256((self.root / path).read_bytes()) != config["manifest_sha256"]:
                self.issue("error", "archive_manifest_hash_mismatch", path, "原物監査で固定したmanifestのSHAと一致しません。")
                continue
            if not isinstance(manifest, dict) or not isinstance(manifest.get("records"), list):
                self.issue("error", "invalid_archive_manifest", path, "原物の全ファイル一覧を読み取れません。")
                continue
            records = manifest["records"]
            decisions = dict(Counter(record.get("decision") for record in records))
            names = [record.get("path_in_bundle") for record in records]
            if len(records) != manifest.get("source_file_count") or len(names) != len(set(names)) or decisions != manifest.get("counts"):
                self.issue("error", "invalid_archive_manifest", path, "原物の件数・採否件数・一意性が一致しません。")
            verified_paths, expected_originals = set(), set()
            checked = Counter()
            for record in records:
                decision = record.get("decision")
                if decision == "withheld_from_public_archive":
                    checked[decision] += 1
                    continue
                if decision not in {"restored_byte_identical", "already_in_baseline"}:
                    self.issue("error", "invalid_archive_manifest", path, "認識できない原物保管の判断です。", decision=decision)
                    continue
                target = record.get("restored_or_existing_path")
                if not isinstance(target, str):
                    self.issue("error", "invalid_archive_manifest", path, "保管先がありません。", record=record.get("path_in_bundle"))
                    continue
                file = (self.root / target).resolve()
                if decision == "restored_byte_identical":
                    expected_originals.add(target)
                if not file.is_relative_to(self.root) or not file.is_file():
                    self.issue("error", "archive_file_missing", target, "manifestが示す復旧原物または既存対応資料がありません。")
                    continue
                data = file.read_bytes()
                if sha256(data) != record.get("sha256") or len(data) != record.get("bytes"):
                    self.issue("error", "archive_file_hash_mismatch", target, "復旧原物または既存対応資料のSHA・サイズが原物監査と一致しません。")
                    continue
                verified_paths.add(target)
                checked[decision] += 1
            actual_originals = {name for name in self.paths if name.startswith(config["root"] + "/original/")}
            if actual_originals != expected_originals:
                self.issue("error", "archive_inventory_mismatch", path, "原物保管フォルダのファイル集合がmanifestと一致しません。", extra=sorted(actual_originals - expected_originals), missing=sorted(expected_originals - actual_originals))
            if sum(item["severity"] == "error" for item in self.issues) != start_errors:
                continue
            catalog_counts = {}
            for catalog in config.get("catalogs", []):
                target, prefix, id_field = catalog["path"], catalog["prefix"], catalog["id_field"]
                rows = self.documents.get(target)
                if target not in verified_paths or not isinstance(rows, list):
                    self.issue("error", "archive_catalog_unverified", target, "参照照合に使う台帳をSHA確認済みの原物として読めません。")
                    continue
                count = 0
                for index, row in enumerate(rows):
                    record_id = row.get(id_field) if isinstance(row, dict) else None
                    if prefix == "Q":
                        valid = isinstance(record_id, str) and record_id in self.questions
                    elif catalog.get("id_pattern"):
                        valid = isinstance(record_id, str) and re.fullmatch(catalog["id_pattern"], record_id)
                    else:
                        match = RECORD_ID.fullmatch(record_id) if isinstance(record_id, str) else None
                        valid = match and match.group(1) == prefix and match.group(2) == batch
                    if not valid:
                        self.issue("error", "invalid_archive_catalog_id", target, "元台帳の識別欄が登録した書式と一致しません。", id=record_id, field=id_field, index=index)
                    elif record_id in self.archive_ids:
                        self.issue("error", "duplicate_archive_catalog_id", target, "指定した原物台帳内でIDが重複しています。", id=record_id)
                    else:
                        self.archive_ids[record_id] = {"path": target, "field": id_field, "index": index, "batch": batch}
                        if prefix == "Q":
                            self.archive_question_states[record_id] = row.get("status")
                        count += 1
                catalog_counts[prefix] = count
                if "expected_count" in catalog and catalog["expected_count"] != count:
                    self.issue("error", "archive_catalog_count_mismatch", target, "原物台帳の件数が監査時の件数と一致しません。", expected=catalog["expected_count"], observed=count)
            self.archives[batch].update({"verified": sum(item["severity"] == "error" for item in self.issues) == start_errors,
                                         "files_checked": dict(checked), "catalog_counts": catalog_counts,
                                         "scope": "監査済み元台帳の参照存在と件数だけを利用。現行の新規記録に加算せず、未公開入力の検証は代行しない。"})

    def check_declared_state(self, path, state, counts, identifiers, batch):
        if not isinstance(state, dict):
            self.issue("error", "invalid_record_shape", path, "状態記録はオブジェクトである必要があります。")
            return
        for field, count in state.get("counts", {}).items():
            if field in COUNTS and count != counts.get(COUNTS[field], 0):
                self.issue("error", "count_mismatch", path, "宣言件数がこの版の実記録件数と一致しません。", field=field, declared=count, observed=counts.get(COUNTS[field], 0))
        declarations = [(field, NEXT_PREFIXES.get(field, field), declared)
                        for field, declared in state.get("next_ids", {}).items()]
        numbering = state.get("numbering", {})
        if not isinstance(numbering, dict):
            self.issue("error", "invalid_record_shape", path, "採番情報はオブジェクトである必要があります。", field="numbering")
        else:
            if "next_search_candidate" in numbering:
                declarations.append(("numbering.next_search_candidate", "L", numbering["next_search_candidate"]))
            if "reserved_search_id" in numbering:
                reserved = numbering["reserved_search_id"]
                match = RECORD_ID.fullmatch(reserved) if isinstance(reserved, str) else None
                if not match or match.group(1) != "L" or match.group(2) != batch or int(match.group(3)) < 1:
                    self.issue("error", "invalid_reference", path, "予約した検索番号の書式・担当範囲が一致しません。", field="numbering.reserved_search_id", id=reserved)
        for field, prefix, declared in declarations:
            if prefix not in TABLES or prefix == "Q":
                continue
            figure = CHAPTER_FIGURE_ID.fullmatch(declared) if prefix == "F" and isinstance(declared, str) else None
            chapter = int(figure.group(1)) if figure else None
            if chapter is not None and chapter not in self.policy.get("batch_chapters", {}).get(batch, []):
                self.issue("error", "figure_outside_batch", path, "次の図表IDの掲載章が担当範囲外です。", id=declared, batch=batch, chapter=chapter)
            expected = next_identifier(prefix, batch, identifiers, chapter)
            if declared != expected:
                self.issue("error", "next_id_mismatch", path, "次のIDが、この版までの最大番号の次ではありません。", field=field, prefix=prefix, declared=declared, expected=expected)

    def ordered_followups(self, folder):
        """Honor declared predecessors without rewriting earlier snapshots.

        Folder names retain their original role as a stable fallback, not as
        evidence that one same-day research pass preceded another.
        """
        paths = [file.relative_to(self.root).as_posix()
                 for file in sorted(folder.glob("followups/**/records.json"))
                 if not self.historical_reason(file.relative_to(self.root).as_posix())]
        current = set(paths)
        ordered, completed, active = [], set(), set()

        def visit(path):
            if path in completed:
                return
            if path in active:
                self.issue("error", "cyclic_followup_dependency", path,
                           "追補の依存関係が循環しています。元記録を確認してください。")
                return
            active.add(path)
            content = self.documents.get(path)
            dependencies = content.get("depends_on_followups", []) if isinstance(content, dict) else []
            if not isinstance(dependencies, list) or any(not isinstance(p, str) for p in dependencies):
                self.issue("error", "invalid_followup_dependencies", path,
                           "追補の依存先はリポジトリ相対パスの配列で指定してください。")
                dependencies = []
            for dependency in dependencies:
                if dependency not in current:
                    self.issue("error", "missing_followup_dependency", path,
                               "同じ調査単位の現行追補に依存先がありません。", dependency=dependency)
                else:
                    visit(dependency)
            active.remove(path)
            completed.add(path)
            ordered.append(path)

        for path in paths:
            visit(path)
        return ordered

    def collect_records(self):
        root = self.root / "research/batches"
        if not root.is_dir():
            self.issue("error", "missing_batches", "research/batches", "調査フォルダがありません。")
            return
        for folder in sorted(root.iterdir()):
            batch = folder.name
            if not folder.is_dir() or not re.fullmatch(r"B\d{2}(?:-\d{2})*", batch):
                continue
            partial = self.policy.get("partial_batches", {}).get(batch)
            archive = self.archives.get(batch, {})
            baseline, effective = Counter(), Counter()
            own_ids = {record_id for record_id, location in self.archive_ids.items() if location["batch"] == batch}
            for prefix, name in TABLES.items():
                path = f"research/batches/{batch}/{name}"
                if path not in self.documents:
                    continue
                rows = self.register_rows(path, self.documents[path], prefix, batch)
                baseline[prefix] = len(rows)
                own_ids.update(row.get("id", row.get("q_id")) for row in rows)
            effective.update(baseline)
            if partial:
                self.issue("warning", "incomplete_batch", f"research/batches/{batch}", partial["reason"], missing_records=partial.get("missing_records", []))
            elif not baseline:
                self.issue("error", "unsupported_batch_schema", f"research/batches/{batch}", "現行のJSON台帳を認識できません。登録方法または不足を方針へ明記してください。")
            state_path = f"research/batches/{batch}/project-state.json"
            if baseline and state_path in self.documents:
                self.check_declared_state(state_path, self.documents[state_path], baseline, own_ids, batch)
            followups = []
            for path in self.ordered_followups(folder):
                content = self.documents.get(path)
                if not isinstance(content, dict):
                    self.issue("error", "invalid_followup_shape", path, "追加調査は定義した項目を持つオブジェクトで保存してください。")
                    continue
                recognized = set(ADDITIONS) | {"issue_updates", "closed_issue_ids", "additional_readings"}
                if not recognized.intersection(content) or any(key.startswith("new_") and key not in ADDITIONS for key in content):
                    self.issue("error", "invalid_followup_shape", path, "認識できない追加記録の項目があります。方針と検査を更新してから登録してください。", fields=list(content))
                additions = {}
                for field, prefix in ADDITIONS.items():
                    if field in content:
                        rows = self.register_rows(path, content[field], prefix, batch, field)
                        additions[prefix] = additions.get(prefix, 0) + len(rows)
                        if prefix not in effective and archive.get("verified"):
                            effective[prefix] = archive["catalog_counts"].get(prefix, 0)
                        effective[prefix] += len(rows)
                        own_ids.update(row["id"] for row in rows)
                self.check_declared_state(path, content, effective, own_ids, batch)
                self.tables.append((path, [content], "followup", batch))
                followups.append({"path": path, "new_records": additions,
                                  "issue_updates": len(content.get("issue_updates", [])),
                                  "closed_issue_ids": content.get("closed_issue_ids", [])})
            next_ids = {prefix: next_identifier(prefix, batch, own_ids) for prefix in effective if prefix != "Q"}
            figure_chapters = sorted({int(match.group(1)) for value in own_ids if (match := CHAPTER_FIGURE_ID.fullmatch(value))})
            chapter_figure_next_ids = {f"CH{chapter:02}": next_identifier("F", batch, own_ids, chapter) for chapter in figure_chapters}
            if figure_chapters and not any(value.startswith(f"F-{batch}-") for value in own_ids):
                next_ids.pop("F", None)
                if len(figure_chapters) == 1:
                    next_ids["F"] = chapter_figure_next_ids[f"CH{figure_chapters[0]:02}"]
            self.batches[batch] = {"coverage": ("legacy_schema_with_verified_archive" if archive.get("verified") else "partial_records_unavailable") if partial else "structured_records",
                                   "baseline_counts": dict(baseline), "followups": followups,
                                   "effective_counts": dict(effective), "next_ids": next_ids,
                                   "chapter_figure_next_ids": chapter_figure_next_ids,
                                   "archived_catalog_counts": archive.get("catalog_counts", {}),
                                   "effective_count_scope": "認識した現行台帳・追補の種類を集計。直下の基礎台帳が欠ける種類はSHA確認済み元台帳の件数を足す。元台帳自体を現行の新規IDとして再登録しない。",
                                   "research_completion_inferred": False}
        taxon_path = "research/batches/B00/species-index.json"
        taxa = self.documents.get(taxon_path, {})
        if isinstance(taxa, dict):
            rows = taxa.get("records", [])
            for index, row in enumerate(rows):
                record_id = row.get("id")
                if not isinstance(record_id, str) or not re.fullmatch(r"T\d{4,}", record_id):
                    self.issue("error", "invalid_id", taxon_path, "種IDの形式が不正です。", index=index, id=record_id)
                elif record_id in self.ids:
                    self.issue("error", "duplicate_id", taxon_path, "種IDが重複しています。", id=record_id)
                else:
                    self.ids[record_id] = {"path": taxon_path, "index": index, "section": "records"}
            if rows and taxa.get("species_count") != len(rows):
                self.issue("error", "count_mismatch", taxon_path, "種索引の宣言件数が一致しません。", observed=len(rows), declared=taxa.get("species_count"))
            if rows:
                self.stats["taxon_index_records"] = len(rows)

    def check_reference(self, record_id, path, field):
        self.stats["reference_occurrences"] += 1
        if record_id.startswith("Q"):
            normalized = record_id.replace("_", "-")
            if normalized not in self.questions:
                self.issue("error", "invalid_question", path, "目次にない質問番号です。", id=record_id, field=field)
            elif "_" in record_id:
                if path in self.policy.get("legacy_question_alias_paths", []):
                    self.issue("info", "legacy_question_alias", path, "履歴の下線表記を照合時だけハイフンへ対応付けました。原記録は保持します。", id=record_id, canonical=normalized, field=field)
                else:
                    self.issue("error", "invalid_question", path, "新しい質問参照に下線表記は使えません。", id=record_id, expected=normalized, field=field)
            return
        if record_id in self.ids:
            return
        if record_id in self.archive_ids and self.archives.get(self.archive_ids[record_id]["batch"], {}).get("verified"):
            self.stats["archive_reference_occurrences"] += 1
            return
        match = RECORD_ID.fullmatch(record_id)
        batch = match.group(2) if match else None
        archived_kind_available = match and self.archives.get(batch, {}).get("verified") and match.group(1) in self.archives[batch]["catalog_counts"]
        if batch in self.policy.get("partial_batches", {}) and not archived_kind_available:
            self.unverifiable[record_id].append({"path": path, "field": field})
        else:
            self.issue("error", "missing_reference", path, "現行台帳に存在しないIDへの参照です。", id=record_id, field=field)

    def walk_references(self, value, path, field="", skipped_fields=()):
        if isinstance(value, dict):
            for key, item in value.items():
                if key in {"next_ids", "baseline_snapshot", "original_result_text"} or field + "/" + key in skipped_fields:
                    continue
                if key.startswith("Q") and re.fullmatch(r"Q\d{2}[-_]\d{2}", key):
                    self.check_reference(key, path, field + "/" + key)
                self.walk_references(item, path, field + "/" + key, skipped_fields)
        elif isinstance(value, list):
            for index, item in enumerate(value):
                self.walk_references(item, path, field + f"/{index}", skipped_fields)
        elif isinstance(value, str):
            for match in ID_IN_TEXT.finditer(value):
                self.check_reference(match.group(), path, field)

    def check_references(self):
        for path, rows, prefix, batch in self.tables:
            chapters = self.policy.get("batch_chapters", {}).get(batch)
            for index, row in enumerate(rows):
                # Validate declared fields themselves, not just ID-looking substrings.
                reference_fields = {"q_ids": "Q", "question_ids": "Q", "source_ids": "S", "claim_ids": "C",
                                    "selected_source_ids": "S", "unresolved_ids": "U", "priority_unresolved_ids": "U",
                                    "figure_ids": "F", "figure_id": "F", "attempts": "L"}
                if prefix in {"C", "U", "F", "M", "Q"}:
                    reference_fields.update({"q": "Q", "question_id": "Q", "q_id": "Q", "sources": "S", "s": "S"})
                if prefix == "L":
                    reference_fields["sources"] = "S"
                if prefix == "C" and (not any(row.get(key) for key in ("q", "q_ids", "question_id", "question_ids"))
                                      or not any(row.get(key) for key in ("sources", "source_ids", "s"))):
                    self.issue("error", "missing_claim_links", path, "主張には対応質問と根拠資料の参照が必要です。", id=row.get("id"))
                for field, expected_prefix in reference_fields.items():
                    if field not in row:
                        continue
                    value = row[field]
                    plural = field.endswith("_ids") or field in {"sources", "s", "attempts"}
                    values = value if isinstance(value, list) else ([value] if isinstance(value, str) and not plural else [None])
                    for record_id in values:
                        if expected_prefix == "Q":
                            valid = isinstance(record_id, str) and QUESTION_ID.fullmatch(record_id)
                        else:
                            match = RECORD_ID.fullmatch(record_id) if isinstance(record_id, str) else None
                            valid = (match and match.group(1) == expected_prefix) or (expected_prefix == "F" and isinstance(record_id, str) and CHAPTER_FIGURE_ID.fullmatch(record_id))
                        if not valid:
                            self.issue("error", "invalid_question" if expected_prefix == "Q" else "invalid_reference", path,
                                       "参照欄の型または番号の書式が一致しません。", field=field, id=record_id, record=row.get("id"))
                # This exact followup field was checked as a candidate above; every
                # other numbering value, including reserved_search_id, stays a reference.
                skipped_fields = {f"/{index}/numbering/next_search_candidate"} if prefix == "followup" else set()
                self.walk_references(row, path, f"/{index}", skipped_fields)
                if prefix in {"C", "U", "F", "M", "Q"}:
                    question_values = [row.get("id")] if prefix == "Q" and "id" in row else []
                    for field in ("q_ids", "q", "q_id", "question_ids", "question_id"):
                        value = row.get(field)
                        if isinstance(value, str):
                            question_values.append(value)
                        elif isinstance(value, list):
                            question_values.extend(value)
                    if chapters:
                        for question in question_values:
                            if isinstance(question, str) and QUESTION_ID.fullmatch(question) and int(question[1:3]) not in chapters:
                                self.issue("error", "question_outside_batch", path, "この記録の質問番号は担当章の範囲外です。", id=row.get("id"), question=question, chapters=chapters)
        for record_id, locations in sorted(self.unverifiable.items()):
            self.issue("warning", "reference_unverifiable", locations[0]["path"], "詳細JSONが未収録のため、この参照の実在を機械的に確定できません。", id=record_id, occurrences=len(locations), locations=locations)

    def check_management(self):
        register_path = "docs/research/question-register.json"
        progress_path = "docs/research/progress.json"
        if not self.policy.get("require_management_records") and register_path not in self.documents and progress_path not in self.documents:
            return {"checked": False, "reason": "管理台帳がこの検査入力にありません。"}
        register = self.documents.get(register_path, {})
        progress = self.documents.get(progress_path, {})
        observed_main = register.get("observed_main")
        if (not isinstance(observed_main, str) or not re.fullmatch(r"[0-9a-f]{40}", observed_main)
                or observed_main != progress.get("observed_main")):
            self.issue("error", "main_observation_mismatch", progress_path,
                       "両管理台帳には同じ観測mainの完全なコミットSHAを記録してください。")
            return {"checked": False, "reason": "観測mainが不一致または未指定です。"}
        completed = subprocess.run(["git", "archive", "--format=tar", observed_main], cwd=self.root, capture_output=True)
        if completed.returncode:
            self.issue("error", "main_observation_unavailable", progress_path,
                       "観測mainをGit履歴から読み取れません。作業中の原稿で代用せず、履歴を取得してください。", observed_main=observed_main)
            return {"checked": False, "observed_main": observed_main, "reason": "観測mainを取得できません。"}
        with tarfile.open(fileobj=io.BytesIO(completed.stdout)) as archive:
            main_files = {member.name: archive.extractfile(member).read() for member in archive.getmembers() if member.isfile()}
        main_documents = {}
        for path, data in main_files.items():
            if not re.fullmatch(r"research/batches/B\d{2}(?:-\d{2})*/(?:[^/]+\.json|followups/.+/records\.json)", path):
                continue
            try:
                main_documents[path] = strict_json(data.decode("utf-8"))
            except (UnicodeError, ValueError) as error:
                self.issue("error", "main_snapshot_invalid", path, str(error), observed_main=observed_main)
        main_batches = {match.group(1) for path in main_files
                        if (match := re.match(r"research/batches/(B\d{2}(?:-\d{2})*)/", path))}
        main_counts, structured_batches, known_statuses = {}, set(), {}
        for batch in main_batches:
            actual = Counter()
            folder = f"research/batches/{batch}/"
            for prefix, name in TABLES.items():
                path = folder + name
                if path not in main_documents:
                    continue
                records = main_documents[path]
                if not isinstance(records, list) or any(not isinstance(row, dict) for row in records):
                    self.issue("error", "main_snapshot_invalid", path, "観測mainの台帳を配列として読めません。")
                    continue
                structured_batches.add(batch)
                actual[prefix] = len(records)
                if prefix == "Q":
                    known_statuses.update({row.get("id", row.get("q_id")): row.get("status") for row in records})
            for path, document in main_documents.items():
                if (not path.startswith(folder + "followups/") or not path.endswith("/records.json")
                        or self.historical_reason(path)):
                    continue
                if not isinstance(document, dict):
                    self.issue("error", "main_snapshot_invalid", path, "観測mainの追補をオブジェクトとして読めません。")
                    continue
                for field, prefix in ADDITIONS.items():
                    additions = document.get(field, [])
                    if not isinstance(additions, list):
                        self.issue("error", "main_snapshot_invalid", path, "観測mainの追補記録を配列として読めません。", field=field)
                    else:
                        actual[prefix] += len(additions)
            main_counts[batch] = actual
        rows = register.get("questions", [])
        ids = [row.get("question_id") for row in rows]
        if len(ids) != len(self.questions) or set(ids) != self.questions or len(ids) != len(set(ids)):
            self.issue("error", "management_question_mismatch", register_path, "管理台帳の質問集合・件数・一意性が目次と一致しません。", count=len(ids), expected=len(self.questions))
        for path, document in [(register_path, register), (progress_path, progress)]:
            if document.get("initial_question_count") != len(self.questions):
                self.issue("error", "management_question_mismatch", path, "初期質問数が目次と一致しません。")
        # Verified restored originals may supplement a legacy batch already in main.
        archive_supplements = {batch for batch in main_batches if self.archives.get(batch, {}).get("verified")}
        for question, status in self.archive_question_states.items():
            if self.archive_ids.get(question, {}).get("batch") in archive_supplements:
                known_statuses.setdefault(question, status)
        # B01 contains a limited state summary, even though its full ledgers are absent.
        b01_state = main_documents.get("research/batches/B01/project-state.json", {})
        for key, status in [("questions_answered_with_stated_scope", "回答あり"), ("questions_limited", "限定的回答"), ("questions_unstarted", "未着手")]:
            known_statuses.update({question: status for question in b01_state.get(key, [])})
        statuses, per_batch = Counter(), defaultdict(list)
        for row in rows:
            question, batch, status = row.get("question_id"), row.get("owner_batch"), row.get("main_status")
            per_batch[batch].append(row)
            statuses[status] += 1
            if not isinstance(question, str) or not QUESTION_ID.fullmatch(question):
                continue
            chapter = int(question[1:3])
            if row.get("chapter_id") != f"CH{chapter:02}" or chapter not in self.policy.get("batch_chapters", {}).get(batch, []) or batch in self.policy.get("coordinating_batches", ["B19"]):
                self.issue("error", "management_question_owner", register_path, "質問の章または主担当が計画と一致しません。", question=question, batch=batch)
            if row.get("question_text") != self.question_text.get(question):
                self.issue("error", "management_question_text", register_path, "質問の全文が目次の定義と一致しません。", question=question)
            if status not in QUESTION_STATES:
                self.issue("error", "invalid_question_status", register_path, "mainの質問状態が定義にありません。", question=question, status=status)
            if question in known_statuses and status != known_statuses[question]:
                self.issue("error", "question_status_mismatch", register_path, "mainの質問状態が既存の質問記録と一致しません。提案中の状態を混ぜないでください。", question=question, expected=known_statuses[question], observed=status)
            if batch not in main_batches and status != "未着手":
                self.issue("error", "question_status_mismatch", register_path, "mainに記録がない調査の状態を進めています。", question=question, batch=batch, observed=status)
            evidence = row.get("evidence_path")
            if evidence and evidence not in main_files:
                self.issue("error", "management_path_missing", register_path, "観測mainに質問状態の根拠ファイルがありません。", question=question, target=evidence)
        if dict(statuses) != progress.get("main_question_status_counts"):
            self.issue("error", "management_status_count", progress_path, "全体のmain質問状態件数が質問台帳と一致しません。", observed=dict(statuses), declared=progress.get("main_question_status_counts"))
        batches = progress.get("batches", [])
        batch_ids = [row.get("batch") for row in batches]
        expected_batches = set(self.policy.get("batch_chapters", {}))
        if len(batch_ids) != len(set(batch_ids)) or set(batch_ids) != expected_batches:
            self.issue("error", "management_batch_mismatch", progress_path, "調査単位の集合または一意性が計画と一致しません。", expected=sorted(expected_batches), observed=batch_ids)
        owned_count = 0
        for row in batches:
            batch = row.get("batch")
            expected_chapters = [f"CH{chapter:02}" for chapter in self.policy.get("batch_chapters", {}).get(batch, [])]
            if row.get("chapters") != expected_chapters:
                self.issue("error", "management_batch_chapters", progress_path, "担当章が計画と一致しません。", batch=batch)
            owned = per_batch.get(batch, [])
            completion_questions = rows if batch in self.policy.get("coordinating_batches", ["B19"]) else owned
            if row.get("research_complete") is True and any(question.get("main_status") in {"未着手", "調査中", "限定的回答", "確認待ち"} for question in completion_questions):
                self.issue("error", "research_completion_conflict", progress_path, "未完了の質問を残したまま研究完了へ変更しています。", batch=batch)
            if batch in self.policy.get("coordinating_batches", ["B19"]):
                if row.get("owns_initial_questions") is not False or row.get("question_count") != len(self.questions) or row.get("main_question_status_counts") or owned:
                    self.issue("error", "management_double_count", progress_path, "全体照合の質問数を新規所有分として足してはいけません。", batch=batch)
            else:
                if row.get("owns_initial_questions") is not True or row.get("question_count") != len(owned):
                    self.issue("error", "management_question_mismatch", progress_path, "主担当の質問件数が質問台帳と一致しません。", batch=batch, observed=len(owned), declared=row.get("question_count"))
                owned_count += row.get("question_count", 0)
                observed_statuses = dict(Counter(question["main_status"] for question in owned))
                if row.get("main_question_status_counts") != observed_statuses:
                    self.issue("error", "management_status_count", progress_path, "調査単位の状態件数が質問台帳と一致しません。", batch=batch, observed=observed_statuses)
            if batch in structured_batches or batch not in main_batches:
                actual = main_counts.get(batch, {})
                for key, declared in row.get("record_counts", {}).items():
                    if key in COUNTS and declared != actual.get(COUNTS[key], 0):
                        self.issue("error", "progress_count_mismatch", progress_path, "管理台帳の件数が観測mainの基礎記録と追加記録の合計に一致しません。", batch=batch, field=key, declared=declared, observed=actual.get(COUNTS[key], 0))
            elif batch in archive_supplements:
                for key, declared in row.get("record_counts", {}).items():
                    prefix = COUNTS.get(key)
                    archived = self.archives[batch]["catalog_counts"]
                    actual = archived.get(prefix, 0) + main_counts.get(batch, {}).get(prefix, 0)
                    if prefix in archived and declared != actual:
                        self.issue("error", "progress_count_mismatch", progress_path, "管理台帳の件数がSHA確認済み元台帳と観測mainの追補の合計に一致しません。", batch=batch, field=key, declared=declared, observed=actual)
            for target in [row.get("main_entry"), *row.get("deliverables", [])]:
                if target and target not in main_files:
                    self.issue("error", "management_path_missing", progress_path, "観測mainに成果ファイルがありません。", batch=batch, target=target)
        if owned_count != len(self.questions):
            self.issue("error", "management_double_count", progress_path, "主担当の質問数合計が目次と一致しません。", owned_count=owned_count, expected=len(self.questions))
        return {"checked": True, "observed_main": observed_main, "main_batches": sorted(main_batches),
                "verified_archive_supplements": sorted(archive_supplements),
                "question_rows": len(rows), "batch_rows": len(batches),
                "owned_question_count": owned_count, "main_status_counts": dict(statuses),
                "proposal_used_for_main_status": False,
                "states_compared_to_structured_evidence": len(known_statuses),
                "limits": "mainの状態・件数・存在は記録した観測コミットのGit履歴と照合。既存の旧形式バッチはSHA確認済み原物で補助。作業木の提案はmainへ加算せず、別途構造を検査。原著の科学的正しさや観測後のGitHub状態は判定しません。"}

    def historical_id_inventory(self):
        definitions = defaultdict(list)

        def visit(value, path, pointer=""):
            if isinstance(value, dict):
                record_id = value.get("id", value.get("q_id"))
                if isinstance(record_id, str) and (RECORD_ID.fullmatch(record_id) or CHAPTER_FIGURE_ID.fullmatch(record_id) or QUESTION_ID.fullmatch(record_id)):
                    definitions[record_id].append({"path": path, "pointer": pointer})
                for key, item in value.items():
                    visit(item, path, pointer + "/" + key)
            elif isinstance(value, list):
                for index, item in enumerate(value):
                    visit(item, path, pointer + f"/{index}")

        for path, content in self.documents.items():
            if "/drafts/" in path or "/reviews/" in path:
                visit(content, path)
        return {"scope": "凍結稿・レビュー記録のID出現。現行の新規発行とは数えません。",
                "definition_occurrences": sum(map(len, definitions.values())),
                "unique_ids": len(definitions),
                "definitions_also_present_in_current": sum(len(locations) for record_id, locations in definitions.items() if record_id in self.ids),
                "repeated_ids": [{"id": record_id, "current_definition": self.ids.get(record_id), "historical_occurrences": locations}
                                 for record_id, locations in sorted(definitions.items()) if len(locations) > 1 or record_id in self.ids]}

    def check_links_and_old_repository(self):
        old_occurrences = []
        generated = set(self.policy.get("generated_report_paths", []))
        anchors = {}
        for path, text in sorted(self.texts.items()):
            if path in generated:
                continue
            historical = self.historical_reason(path)
            for number, line in enumerate(text.splitlines(), 1):
                for identifier in self.policy.get("legacy_repository_identifiers", []):
                    count = line.lower().count(identifier.lower())
                    if not count:
                        continue
                    category = "policy" if path == self.policy_path else ("historical" if historical else "current")
                    old_occurrences.append({"path": path, "line": number, "identifier": identifier,
                                            "count": count, "classification": category,
                                            "reason": "旧表記の検出規則" if category == "policy" else historical})
                    if category == "current":
                        self.issue("error", "legacy_repository_current", path, "現在の案内に旧リポジトリ表記が残っています。", line=number, identifier=identifier)
            if not path.endswith(".md"):
                continue
            for target, line in markdown_links(text):
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc:
                    continue
                self.stats["relative_links"] += 1
                decoded = unquote(parsed.path).replace("\\(", "(").replace("\\)", ")")
                destination = ((self.root if decoded.startswith("/") else (self.root / path).parent) / decoded.lstrip("/")).resolve() if decoded else self.root / path
                severity = "warning" if historical else "error"
                if not destination.is_relative_to(self.root) or not destination.exists():
                    self.issue(severity, "historical_broken_relative_link" if historical else "broken_relative_link", path, "相対リンクの参照先がありません。", line=line, target=target, historical_reason=historical)
                elif parsed.fragment and destination.suffix == ".md":
                    key = destination.relative_to(self.root).as_posix()
                    if key not in anchors:
                        anchors[key] = markdown_anchors(self.texts.get(key, destination.read_text(encoding="utf-8")))
                    if unquote(parsed.fragment) not in anchors[key]:
                        self.issue(severity, "historical_broken_anchor" if historical else "broken_anchor", path, "Markdownの見出しへのリンクが一致しません。", line=line, target=target, historical_reason=historical)
        occurrence_counts = Counter()
        for item in old_occurrences:
            occurrence_counts[item["classification"]] += item["count"]
        return {"occurrences": old_occurrences,
                "counts": dict(occurrence_counts),
                "generated_reports_excluded": sorted(generated.intersection(self.texts))}

    def check_protection(self):
        path = self.policy.get("baseline_manifest", "")
        manifest = self.documents.get(path)
        if not isinstance(manifest, dict) or not isinstance(manifest.get("files"), list):
            self.issue("error", "missing_baseline_manifest", path, "既存ファイルの固定SHA一覧がありません。")
            return {}
        base = self.policy.get("baseline_commit")
        expected = {entry["path"]: entry["sha256"] for entry in manifest["files"]}
        if len(expected) != len(manifest["files"]) or manifest.get("baseline_commit") != base:
            self.issue("error", "baseline_manifest_mismatch", path, "基準コミットまたはファイルの一意性が一致しません。")
        completed = subprocess.run(["git", "archive", "--format=tar", base], cwd=self.root, capture_output=True)
        if completed.returncode:
            self.issue("error", "baseline_commit_unavailable", path, "基準コミットをGitから取得できません。履歴を取得してから再実行してください。", baseline_commit=base)
        else:
            with tarfile.open(fileobj=io.BytesIO(completed.stdout)) as archive:
                baseline_data = {member.name: archive.extractfile(member).read() for member in archive.getmembers() if member.isfile()}
                actual = {name: sha256(data) for name, data in baseline_data.items()}
            if actual != expected:
                self.issue("error", "baseline_manifest_mismatch", path, "固定SHA一覧が基準コミットの実内容と一致しません。", differences=sorted(key for key in set(actual) | set(expected) if actual.get(key) != expected.get(key)))
            for name, allowed_fields in self.policy.get("allowed_json_changes", {}).items():
                if name not in baseline_data or name not in self.documents:
                    self.issue("error", "protected_json_field_changed", name, "比較するJSONが基準または現行にありません。")
                    continue

                def changes(old, new, pointer=""):
                    if isinstance(old, dict) and isinstance(new, dict):
                        for key in sorted(set(old) | set(new)):
                            child = pointer + "/" + key
                            if key not in old or key not in new:
                                yield child
                            else:
                                yield from changes(old[key], new[key], child)
                    elif old != new:
                        yield pointer

                unexpected = [field for field in changes(strict_json(baseline_data[name].decode("utf-8")), self.documents[name])
                              if not any(field == permitted or field.startswith(permitted + "/") for permitted in allowed_fields)]
                if unexpected:
                    self.issue("error", "protected_json_field_changed", name, "案内更新の許可に含まれないJSON項目が変わっています。", fields=unexpected)
        allowed = {entry["path"]: entry["reason"] for entry in self.policy.get("allowed_existing_changes", [])}
        approved = {entry["path"]: entry.get("approved_sha256") for entry in self.policy.get("allowed_existing_changes", [])}
        observed = []
        for name, digest in expected.items():
            file = self.root / name
            if not file.is_file():
                self.issue("error", "protected_file_missing", name, "基準コミットにあるファイルが削除されています。")
                continue
            current = sha256(file.read_bytes())
            if name in approved and ((approved[name] and current != approved[name]) or (not approved[name] and self.policy.get("require_approved_change_hashes"))):
                self.issue("error", "approved_change_hash_mismatch", name, "独立レビュー後に記録した許可版のSHAと一致しません。", approved_sha256=approved[name], current_sha256=current)
            if current == digest:
                continue
            if name not in allowed or not allowed[name]:
                self.issue("error", "protected_file_changed", name, "変更を許可していない既存資料のSHAが変わっています。", baseline_sha256=digest, current_sha256=current)
            else:
                observed.append({"path": name, "reason": allowed[name], "baseline_sha256": digest, "current_sha256": current})
        additions = [name for name in self.paths if name not in expected]
        for name in additions:
            if not any(fnmatch.fnmatchcase(name, pattern) for pattern in self.policy.get("allowed_new_paths", [])):
                self.issue("error", "unapproved_new_file", name, "今回の追加許可範囲外にファイルがあります。")
        return {"baseline_commit": base, "baseline_files": len(expected),
                "allowed_existing_changes_observed": observed, "new_files": additions,
                "unchanged_files": len(expected) - len(observed) - sum(item["code"] in {"protected_file_missing", "protected_file_changed"} for item in self.issues)}

    def run(self):
        self.read_files()
        self.check_questions()
        self.check_archives()
        self.collect_records()
        self.check_references()
        management = self.check_management()
        historical = self.historical_id_inventory()
        old_repository = self.check_links_and_old_repository()
        protection = self.check_protection()
        counts = Counter(item["severity"] for item in self.issues)
        return {"schema_version": "1.0", "checked_at_utc": datetime.now(timezone.utc).isoformat(),
                "status": "fail" if counts["error"] else "pass_with_limits",
                "exit_zero_means": "対象とした機械検査で阻害エラーがないこと。研究完了・科学的正しさ・外部URL到達を意味しません。",
                "summary": {"errors": counts["error"], "warnings": counts["warning"], "information": counts["info"], **dict(self.stats)},
                "batches": self.batches, "archives": self.archives, "management": management, "historical_ids": historical,
                "legacy_repository": old_repository, "protection": protection,
                "limitations": ["原著の科学的正しさ、全文閲覧、統計の再現、未解決事項の解消は判定しません。",
                                "外部URLの到達確認はしません。相対リンクとMarkdown見出しをローカルで確認します。",
                                "台帳間の完全な科学的対応ではなく、認識したJSON記録のID・参照・質問・件数を確認します。",
                                "凍結稿・レビュー記録の重複IDは別集計し、現行の新規記録として数えません。"],
                "issues": self.issues}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--policy", default="docs/research/validation-policy.json")
    parser.add_argument("--json", action="store_true", help="Print the full machine-readable result")
    parser.add_argument("--output", type=Path, help="Explicitly save a new JSON audit report")
    args = parser.parse_args(argv)
    try:
        validator = Validator(args.repo, args.policy)
        result = validator.run()
        encoded = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
        if args.output:
            output = args.output.resolve()
            if output.is_relative_to(validator.root):
                relative = output.relative_to(validator.root).as_posix()
                if relative not in validator.policy.get("generated_report_paths", []):
                    raise ValueError("リポジトリ内の出力先は方針に登録した検査報告パスだけにしてください。既存の証拠は上書きしません。")
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(encoded, encoding="utf-8")
        if args.json:
            print(encoded, end="")
        else:
            print(f"{result['status']}: errors={result['summary']['errors']}, warnings={result['summary']['warnings']}, JSON={result['summary'].get('json_files', 0)}")
            for issue in result["issues"]:
                if issue["severity"] == "error":
                    print(f"ERROR {issue['code']}: {issue['path']} — {issue['message']} {json.dumps(issue.get('detail', {}), ensure_ascii=False)}")
            print(result["exit_zero_means"])
        return 1 if result["summary"]["errors"] else 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        result = {"status": "fail", "issues": [{"severity": "error", "code": "validator_configuration", "path": args.policy, "message": str(error)}]}
        print(json.dumps(result, ensure_ascii=False) if args.json else "ERROR validator_configuration: " + str(error))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
