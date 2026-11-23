"""Regression checks for selecting prose without inflating book progress."""
import hashlib
from pathlib import Path
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
from recount_post37 import BASE_BOOK, BOOK_ADDITIONS, inspect_book


class SelectedManuscriptTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.path = "chapter.md"
        self.body = "測った値を、条件 とともに読む。"
        (self.root / self.path).write_text("# 見出しは数えない\n\n" + self.body + "\n\n> 注も数えない\n")
        self.spec = {"chapter_id": "CH01", "written": True, "planned_title": "説明",
                     "manuscript_path": self.path, "paragraph_map": "maps/one.json"}
        self.row = {"paragraph_id": "P-CH01-001", "chapter_id": "CH01", "text": self.body,
                    "text_sha256": hashlib.sha256(self.body.encode()).hexdigest(),
                    "body_characters_excluding_whitespace": len(self.body.replace(" ", "")),
                    "source_ids": ["S-B00-001"], "claim_ids": ["C-B00-001"]}
        self.docs = {BASE_BOOK + "manuscript-state.json": {"chapters": [self.spec]},
                     "maps/one.json": {"paragraphs": [self.row]}}
        self.ids = {"S-B00-001": {}, "C-B00-001": {}}

    def result(self):
        return inspect_book(self.root, self.docs, self.ids)[0]

    def test_only_mapped_prose_counts_and_acceptance_is_separate(self):
        result = self.result()
        self.assertEqual(result["errors"], [])
        self.assertEqual(result["body_characters"], len(self.body.replace(" ", "")))
        self.assertEqual(result["paragraph_count"], 1)
        self.assertEqual(result["whole_chapters_accepted"], 0)

    def test_duplicated_selected_segment_is_rejected_and_not_double_counted(self):
        self.docs[BOOK_ADDITIONS] = {"segments": [{**self.spec, "selected": True, "origin": "test"}]}
        result = self.result()
        self.assertTrue(any("duplicate selected segment" in e for e in result["errors"]))
        self.assertEqual(result["paragraph_count"], 1)

    def test_duplicate_paragraph_identity_in_different_files_is_rejected(self):
        (self.root / "copy.md").write_text(self.body)
        self.docs[BOOK_ADDITIONS] = {"segments": [{**self.spec, "manuscript_path": "copy.md",
                                                  "selected": True, "origin": "test"}]}
        self.assertTrue(any("duplicate paragraph id" in e for e in self.result()["errors"]))

    def test_missing_evidence_is_rejected(self):
        del self.ids["S-B00-001"]
        self.assertTrue(any("undefined paragraph reference" in e for e in self.result()["errors"]))

    def test_silent_prose_or_hash_changes_are_rejected(self):
        (self.root / self.path).write_text("違う本文")
        self.row["text_sha256"] = "0" * 64
        errors = self.result()["errors"]
        self.assertTrue(any("paragraph not in manuscript" in e for e in errors))
        self.assertTrue(any("paragraph hash mismatch" in e for e in errors))

    def test_legacy_opening_requires_unique_actual_paragraph(self):
        del self.row["text"]
        self.row["opening"] = "測った値"
        self.assertEqual(self.result()["errors"], [])
        (self.root / self.path).write_text(self.body + "\n\n測った値の別段落。")
        result = self.result()
        self.assertTrue(any("nonunique paragraph opening" in e for e in result["errors"]))
        self.assertEqual(result["paragraph_count"], 0)

    def test_explicit_replacement_counts_new_paragraph_once_and_preserves_old(self):
        new_body = "原著の記載にも、未確定の部分がある。"
        (self.root / "revision.md").write_text(new_body)
        self.docs["maps/revision.json"] = {"paragraphs": [{**self.row,
            "paragraph_id": "P-CH01-002", "text": new_body,
            "text_sha256": hashlib.sha256(new_body.encode()).hexdigest(),
            "body_characters_excluding_whitespace": len(new_body),
            "replaces_paragraph_id": "P-CH01-001"}]}
        self.docs[BOOK_ADDITIONS] = {"segments": [{**self.spec, "manuscript_path": "revision.md",
            "paragraph_map": "maps/revision.json", "selected": True, "origin": "reviewed-revision"}],
            "replacements": [{"old_paragraph_id": "P-CH01-001", "new_paragraph_id": "P-CH01-002"}]}
        result = self.result()
        self.assertEqual(result["errors"], [])
        self.assertEqual(result["body_characters"], len(new_body))
        self.assertEqual([r["paragraph_id"] for r in result["paragraphs"]], ["P-CH01-002"])
        self.assertIn(self.body, (self.root / self.path).read_text())

    def test_replacement_with_missing_new_paragraph_is_rejected(self):
        self.docs[BOOK_ADDITIONS] = {"segments": [], "replacements": [
            {"old_paragraph_id": "P-CH01-001", "new_paragraph_id": "P-CH01-999"}]}
        self.assertTrue(any("replacement target missing" in e for e in self.result()["errors"]))

    def add_two_revision_chain(self):
        additions = []
        for index, body in [(2, "初回の改訂。"), (3, "別担当確認後の再改訂。")]:
            path = f"revision{index}.md"
            map_path = f"maps/revision{index}.json"
            (self.root / path).write_text(body)
            self.docs[map_path] = {"paragraphs": [{**self.row,
                "paragraph_id": f"P-CH01-00{index}", "text": body,
                "text_sha256": hashlib.sha256(body.encode()).hexdigest(),
                "body_characters_excluding_whitespace": len(body),
                "replaces_paragraph_id": f"P-CH01-00{index - 1}"}]}
            additions.append({**self.spec, "manuscript_path": path,
                "paragraph_map": map_path, "selected": True, "origin": "chain"})
        self.docs[BOOK_ADDITIONS] = {"segments": additions, "replacements": [
            {"old_paragraph_id": "P-CH01-001", "new_paragraph_id": "P-CH01-002"},
            {"old_paragraph_id": "P-CH01-002", "new_paragraph_id": "P-CH01-003"}]}

    def test_successive_revisions_count_only_the_last_and_keep_both_old_versions(self):
        self.add_two_revision_chain()
        result = self.result()
        self.assertEqual(result["errors"], [])
        self.assertEqual([p["paragraph_id"] for p in result["paragraphs"]], ["P-CH01-003"])
        self.assertEqual(len(result["excluded_replaced_paragraphs"]), 2)
        self.assertEqual(result["body_characters"], len("別担当確認後の再改訂。"))

    def test_intermediate_revision_must_preserve_its_declared_parent(self):
        self.add_two_revision_chain()
        self.docs["maps/revision2.json"]["paragraphs"][0]["replaces_paragraph_id"] = "WRONG"
        self.assertTrue(any("replacement map disagrees" in e for e in self.result()["errors"]))

    def test_replacement_cycle_is_rejected(self):
        self.add_two_revision_chain()
        self.docs[BOOK_ADDITIONS]["replacements"].append({
            "old_paragraph_id": "P-CH01-003", "new_paragraph_id": "P-CH01-001"})
        self.assertTrue(any("cycle" in e for e in self.result()["errors"]))


if __name__ == "__main__":
    unittest.main()
