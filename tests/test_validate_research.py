"""Small, offline fixtures for failures the repository gate must detect."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_research.py"


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.write("docs/research/01-book-outline.md", "| Q09-01 | A question |\n")
        self.write("README.md", "[Question](docs/research/01-book-outline.md)\n")
        self.write("protected.md", "Preserved evidence.\n")
        self.batch = "research/batches/B04/"
        self.write_json(self.batch + "sources.json", [{"id": "S-B04-001"}])
        self.write_json(self.batch + "claims.json", [{"id": "C-B04-001", "q": "Q09-01", "sources": ["S-B04-001"]}])
        self.write_json(self.batch + "questions.json", [{"id": "Q09-01", "status": "限定的回答", "claim_ids": ["C-B04-001"], "source_ids": ["S-B04-001"]}])
        self.write_json(self.batch + "project-state.json", {"counts": {"sources": 1, "claims": 1, "questions": 1}, "next_ids": {"S": "S-B04-002", "C": "C-B04-002"}})
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        subprocess.run(["git", "add", "."], cwd=self.root, check=True)
        subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", "fixture"], cwd=self.root, check=True)
        base = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=self.root, text=True).strip()
        files = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", base], cwd=self.root, text=True).splitlines()
        self.write_json("manifest.json", {"baseline_commit": base, "files": [{"path": path, "sha256": hashlib.sha256((self.root / path).read_bytes()).hexdigest()} for path in files]})
        self.policy = {
            "schema_version": "1.0", "baseline_commit": base,
            "baseline_manifest": "manifest.json",
            "canonical_repository": "https://github.com/chameleonjp-lab/chameleon_library",
            "legacy_repository_identifiers": ["chameleonjp-lab/odoleon"],
            "allowed_existing_changes": [{"path": path, "reason": "Fixture input under test"} for path in files if path != "protected.md"],
            "allowed_new_paths": ["manifest.json", "policy.json", "research/batches/B04/**"],
            "historical_paths": [{"pattern": "research/batches/*/drafts/**", "reason": "Frozen version"}],
            "partial_batches": {}, "batch_chapters": {"B04": [9]},
            "outline_path": "docs/research/01-book-outline.md",
            "expected_question_count": 1,
            "generated_report_paths": [],
        }
        self.write_json("policy.json", self.policy)

    def write(self, path, text):
        destination = self.root / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(text, encoding="utf-8")

    def write_json(self, path, value):
        self.write(path, json.dumps(value, ensure_ascii=False, indent=2) + "\n")

    def run_validation(self):
        completed = subprocess.run([sys.executable, str(SCRIPT), "--repo", str(self.root), "--policy", "policy.json", "--json"], text=True, capture_output=True)
        self.assertIn(completed.returncode, (0, 1), completed.stderr)
        return completed.returncode, json.loads(completed.stdout)

    def assert_fails_with(self, code):
        status, result = self.run_validation()
        self.assertEqual(status, 1, result)
        self.assertIn(code, {issue["code"] for issue in result["issues"] if issue["severity"] == "error"}, result)

    def test_future_namespace_and_frozen_copy_do_not_create_current_duplicates(self):
        self.write_json(self.batch + "drafts/v1/sources.json", [{"id": "S-B04-001"}])
        status, result = self.run_validation()
        self.assertEqual(status, 0, result)
        self.assertEqual(result["batches"]["B04"]["effective_counts"]["S"], 1)
        self.assertEqual(result["historical_ids"]["definitions_also_present_in_current"], 1)

    def test_current_id_reuse_in_followup_is_rejected(self):
        self.write_json(self.batch + "followups/2026-11-22/records.json", {"new_sources": [{"id": "S-B04-001"}]})
        self.assert_fails_with("duplicate_id")

    def test_followup_dependencies_preserve_earlier_snapshot_counts(self):
        older = self.batch + "followups/2026-11-22-z-observation/records.json"
        newer = self.batch + "followups/2026-11-22-a-husbandry/records.json"
        self.write_json(older, {"new_sources": [{"id": "S-B04-002"}],
                                "counts": {"sources": 2}, "next_ids": {"S": "S-B04-003"}})
        self.write_json(newer, {"new_sources": [{"id": "S-B04-003"}],
                                "depends_on_followups": [older],
                                "counts": {"sources": 3}, "next_ids": {"S": "S-B04-004"}})
        status, result = self.run_validation()
        self.assertEqual(status, 0, result)
        self.assertEqual([f["path"] for f in result["batches"]["B04"]["followups"]], [older, newer])

    def test_missing_followup_dependency_is_rejected(self):
        self.write_json(self.batch + "followups/new/records.json",
                        {"new_sources": [], "depends_on_followups": [self.batch + "followups/missing/records.json"]})
        self.assert_fails_with("missing_followup_dependency")

    def test_legacy_followup_order_uses_path_components(self):
        older = self.batch + "followups/2026-11-21/records.json"
        newer = self.batch + "followups/2026-11-21-extra/records.json"
        self.write_json(older, {"new_sources": [{"id": "S-B04-002"}],
                                "counts": {"sources": 2}, "next_ids": {"S": "S-B04-003"}})
        self.write_json(newer, {"new_sources": [{"id": "S-B04-003"}],
                                "counts": {"sources": 3}, "next_ids": {"S": "S-B04-004"}})
        status, result = self.run_validation()
        self.assertEqual(status, 0, result)
        self.assertEqual([f["path"] for f in result["batches"]["B04"]["followups"]], [older, newer])

    def test_cyclic_followup_dependency_is_rejected(self):
        first = self.batch + "followups/first/records.json"
        second = self.batch + "followups/second/records.json"
        self.write_json(first, {"new_sources": [], "depends_on_followups": [second]})
        self.write_json(second, {"new_sources": [], "depends_on_followups": [first]})
        self.assert_fails_with("cyclic_followup_dependency")

    def test_frozen_followup_is_not_counted_in_worktree_or_observed_main(self):
        record = {"new_sources": [{"id": "S-B04-002"}]}
        self.write_json(self.batch + "followups/2026-11-22/records.json", record)
        self.write_json(self.batch + "followups/2026-11-22/drafts/v0.1/records.json", record)
        subprocess.run(["git", "add", self.batch + "followups"], cwd=self.root, check=True)
        subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", "followup and its frozen draft"], cwd=self.root, check=True)
        observed = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=self.root, text=True).strip()
        self.management_fixture()
        for path in ("docs/research/question-register.json", "docs/research/progress.json"):
            document = json.loads((self.root / path).read_text())
            document["observed_main"] = observed
            if "batches" in document:
                document["batches"][0]["record_counts"]["sources"] = 2
            self.write_json(path, document)
        status, result = self.run_validation()
        self.assertEqual(status, 0, result)
        self.assertEqual(result["batches"]["B04"]["effective_counts"]["S"], 2)
        self.assertEqual(len(result["batches"]["B04"]["followups"]), 1)

    def test_missing_reference_is_rejected(self):
        self.write_json(self.batch + "claims.json", [{"id": "C-B04-001", "q": "Q09-01", "sources": ["S-B04-999"]}])
        self.assert_fails_with("missing_reference")

    def test_question_outside_registered_outline_is_rejected(self):
        self.write_json(self.batch + "claims.json", [{"id": "C-B04-001", "q": "Q31-01", "sources": ["S-B04-001"]}])
        self.assert_fails_with("invalid_question")

    def test_declared_count_and_next_id_are_checked_against_records(self):
        self.write_json(self.batch + "project-state.json", {"counts": {"sources": 2}, "next_ids": {"S": "S-B04-001"}})
        status, result = self.run_validation()
        self.assertEqual(status, 1)
        self.assertTrue({"count_mismatch", "next_id_mismatch"} <= {issue["code"] for issue in result["issues"]}, result)

    def test_template_chapter_figures_and_existing_batch_figures_keep_their_ids(self):
        for record_id, next_id in [("F-CH09-01", "F-CH09-02"), ("F-B04-001", "F-B04-002")]:
            with self.subTest(record_id=record_id):
                self.write_json(self.batch + "figure-designs.json", [{"id": record_id, "q": "Q09-01", "sources": ["S-B04-001"]}])
                self.write_json(self.batch + "drafts/v1/figure-designs.json", [{"id": record_id, "q": "Q09-01"}])
                self.write_json(self.batch + "project-state.json", {"counts": {"figures": 1}, "next_ids": {"figure": next_id}})
                status, result = self.run_validation()
                self.assertEqual(status, 0, result)
                self.assertEqual(result["batches"]["B04"]["baseline_counts"]["F"], 1)
                self.assertEqual(result["batches"]["B04"]["next_ids"]["F"], next_id)
                self.assertEqual(result["historical_ids"]["definitions_also_present_in_current"], 1)

    def test_chapter_figure_ownership_and_next_number_are_checked(self):
        self.write_json(self.batch + "figure-designs.json", [{"id": "F-CH10-01", "q": "Q09-01"}])
        self.assert_fails_with("figure_outside_batch")
        self.write_json(self.batch + "figure-designs.json", [{"id": "F-CH09-01", "q": "Q09-01"}])
        self.write_json(self.batch + "project-state.json", {"counts": {"figures": 1}, "next_ids": {"figure": "F-CH09-01"}})
        self.assert_fails_with("next_id_mismatch")

    def test_chapter_figure_references_cannot_be_missing_or_malformed(self):
        self.write_json(self.batch + "figure-designs.json", [{"id": "F-CH09-01", "q": "Q09-01"}])
        for reference, code in [("F-CH09-99", "missing_reference"), ("F-CH09-XYZ", "invalid_reference")]:
            with self.subTest(reference=reference):
                self.write_json(self.batch + "claims.json", [{"id": "C-B04-001", "q": "Q09-01", "sources": ["S-B04-001"], "figure_ids": [reference]}])
                self.assert_fails_with(code)

    def search_records_followup_fixture(self):
        record = {"new_searches": [{"id": "L-B04-001"}],
                  "search_records": [{"id": "L-B04-002", "question_ids": ["Q09-01"], "sources": ["S-B04-001"]}],
                  "counts": {"search_records": 2},
                  "numbering": {"reserved_search_id": "L-B04-002", "next_search_candidate": "L-B04-003"}}
        path = self.batch + "followups/2026-11-22/records.json"
        self.write_json(path, record)
        return path, record

    def test_search_records_alias_preserves_frozen_and_observed_main_boundaries(self):
        path, record = self.search_records_followup_fixture()
        self.write_json(self.batch + "followups/2026-11-22/drafts/v1/records.json", record)
        self.management_fixture()
        progress_path = "docs/research/progress.json"
        progress = json.loads((self.root / progress_path).read_text())
        progress["batches"][0]["record_counts"]["searches"] = 0
        self.write_json(progress_path, progress)
        status, result = self.run_validation()
        self.assertEqual(status, 0, result)
        self.assertEqual(result["batches"]["B04"]["effective_counts"]["L"], 2)
        self.assertEqual(result["batches"]["B04"]["followups"][0]["new_records"]["L"], 2)
        self.assertEqual(result["batches"]["B04"]["next_ids"]["L"], "L-B04-003")
        subprocess.run(["git", "add", self.batch + "followups"], cwd=self.root, check=True)
        subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", "search followup and frozen copy"], cwd=self.root, check=True)
        observed = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=self.root, text=True).strip()
        for path in ("docs/research/question-register.json", progress_path):
            document = json.loads((self.root / path).read_text())
            document["observed_main"] = observed
            if "batches" in document:
                document["batches"][0]["record_counts"]["searches"] = 2
            self.write_json(path, document)
        status, result = self.run_validation()
        self.assertEqual(status, 0, result)
        self.assertEqual(len(result["batches"]["B04"]["followups"]), 1)

    def test_search_candidate_is_validated_and_other_numbering_fields_remain_references(self):
        path, original = self.search_records_followup_fixture()
        for field, value, code in [("next_search_candidate", "L-B04-002", "next_id_mismatch"),
                                   ("next_search_candidate", "L-B04-XYZ", "next_id_mismatch"),
                                   ("reserved_search_id", "L-B04-999", "missing_reference"),
                                   ("reserved_search_id", "L-B04-XYZ", "invalid_reference"),
                                   ("note", "L-B04-999", "missing_reference")]:
            with self.subTest(field=field, value=value):
                record = json.loads(json.dumps(original))
                record["numbering"][field] = value
                self.write_json(path, record)
                self.assert_fails_with(code)

    def test_search_records_alias_rejects_duplicate_ids_and_nonarray_input(self):
        path, record = self.search_records_followup_fixture()
        record["search_records"][0]["id"] = "L-B04-001"
        self.write_json(path, record)
        self.assert_fails_with("duplicate_id")
        record["search_records"] = {}
        self.write_json(path, record)
        self.assert_fails_with("invalid_record_shape")

    def test_search_count_and_next_id_aliases_are_not_silently_ignored(self):
        path, record = self.search_records_followup_fixture()
        record["counts"]["search_records"] = 3
        record["next_ids"] = {"search": "L-B04-002"}
        self.write_json(path, record)
        status, result = self.run_validation()
        self.assertEqual(status, 1, result)
        self.assertTrue({"count_mismatch", "next_id_mismatch"} <= {issue["code"] for issue in result["issues"]}, result)

    def test_broken_relative_link_and_current_legacy_url_are_rejected(self):
        self.write("README.md", "[Missing](absent.md)\nhttps://github.com/chameleonjp-lab/odoleon\n")
        status, result = self.run_validation()
        self.assertEqual(status, 1)
        self.assertTrue({"broken_relative_link", "legacy_repository_current"} <= {issue["code"] for issue in result["issues"]}, result)

    def test_footnote_text_is_not_a_link_but_its_links_are_checked(self):
        self.write("README.md", "本文[^note]。\n\n[^note]: 史料の説明。[出典](docs/research/01-book-outline.md)。\n")
        status, result = self.run_validation()
        self.assertEqual(status, 0, result)
        self.write("README.md", "本文[^note]。\n\n[^note]: 史料の説明。[出典](absent.md)。\n")
        self.assert_fails_with("broken_relative_link")

    def test_duplicate_json_key_is_rejected_instead_of_silently_overwritten(self):
        self.write(self.batch + "sources.json", '[{"id":"S-B04-001","id":"S-B04-002"}]')
        self.assert_fails_with("invalid_json")

    def test_unapproved_change_to_existing_evidence_is_rejected(self):
        self.write("protected.md", "Changed evidence.\n")
        self.assert_fails_with("protected_file_changed")

    def test_manifest_cannot_mask_an_evidence_change(self):
        self.write("protected.md", "Changed evidence.\n")
        manifest = json.loads((self.root / "manifest.json").read_text())
        for item in manifest["files"]:
            if item["path"] == "protected.md":
                item["sha256"] = hashlib.sha256((self.root / item["path"]).read_bytes()).hexdigest()
        self.write_json("manifest.json", manifest)
        self.assert_fails_with("baseline_manifest_mismatch")

    def test_legacy_question_alias_is_not_accepted_in_new_records(self):
        self.write_json(self.batch + "claims.json", [{"id": "C-B04-001", "q": "Q09_01", "sources": ["S-B04-001"]}])
        self.assert_fails_with("invalid_question")

    def test_historical_url_occurrences_are_counted_even_on_the_same_line(self):
        self.write(self.batch + "drafts/v1/README.md", "https://github.com/chameleonjp-lab/odoleon https://github.com/chameleonjp-lab/odoleon\n")
        status, result = self.run_validation()
        self.assertEqual(status, 0, result)
        self.assertEqual(result["legacy_repository"]["counts"]["historical"], 2)

    def test_metadata_permission_does_not_allow_scientific_state_changes(self):
        self.policy["allowed_json_changes"] = {self.batch + "project-state.json": ["/publication"]}
        self.write_json("policy.json", self.policy)
        self.write_json(self.batch + "project-state.json", {"counts": {"sources": 1, "claims": 1, "questions": 1}, "next_ids": {"S": "S-B04-002", "C": "C-B04-002"}, "is_complete": True})
        self.assert_fails_with("protected_json_field_changed")

    def management_fixture(self):
        self.policy["allowed_new_paths"].extend(["docs/research/question-register.json", "docs/research/progress.json"])
        self.write_json("policy.json", self.policy)
        self.write_json("docs/research/question-register.json", {"observed_main": self.policy["baseline_commit"], "initial_question_count": 1, "questions": [{"question_id": "Q09-01", "chapter_id": "CH09", "owner_batch": "B04", "question_text": "A question", "main_status": "限定的回答", "evidence_path": self.batch + "questions.json", "proposal": {"stage": "調査中"}}]})
        self.write_json("docs/research/progress.json", {"observed_main": self.policy["baseline_commit"], "initial_question_count": 1, "main_question_status_counts": {"限定的回答": 1}, "batches": [{"batch": "B04", "chapters": ["CH09"], "owns_initial_questions": True, "question_count": 1, "main_question_status_counts": {"限定的回答": 1}, "record_counts": {"sources": 1, "claims": 1}, "main_entry": self.batch + "questions.json", "deliverables": [], "research_complete": False}]})

    def proposed_batch_fixture(self):
        self.management_fixture()
        self.write("docs/research/01-book-outline.md", "| Q09-01 | A question |\n| Q10-01 | A proposed question |\n")
        self.policy["expected_question_count"] = 2
        self.policy["batch_chapters"]["B05"] = [10]
        self.policy["allowed_new_paths"].append("research/batches/B05/**")
        self.write_json("policy.json", self.policy)
        folder = "research/batches/B05/"
        self.write_json(folder + "sources.json", [{"id": "S-B05-001"}])
        self.write_json(folder + "claims.json", [{"id": "C-B05-001", "q": "Q10-01", "sources": ["S-B05-001"]}])
        self.write_json(folder + "questions.json", [{"id": "Q10-01", "status": "限定的回答", "claim_ids": ["C-B05-001"], "source_ids": ["S-B05-001"]}])
        self.write_json(folder + "project-state.json", {"counts": {"sources": 1, "claims": 1, "questions": 1}})
        register = json.loads((self.root / "docs/research/question-register.json").read_text())
        register["initial_question_count"] = 2
        register["questions"].append({"question_id": "Q10-01", "chapter_id": "CH10", "owner_batch": "B05", "question_text": "A proposed question", "main_status": "未着手", "evidence_path": None, "proposal": {"stage": "調査中"}})
        progress = json.loads((self.root / "docs/research/progress.json").read_text())
        progress["initial_question_count"] = 2
        progress["main_question_status_counts"] = {"限定的回答": 1, "未着手": 1}
        progress["batches"].append({"batch": "B05", "chapters": ["CH10"], "owns_initial_questions": True, "question_count": 1, "main_question_status_counts": {"未着手": 1}, "record_counts": {"sources": 0, "claims": 0}, "main_entry": None, "deliverables": [], "research_complete": False})
        self.write_json("docs/research/question-register.json", register)
        self.write_json("docs/research/progress.json", progress)
        return folder, register, progress

    def test_proposed_batch_and_followup_do_not_change_observed_main(self):
        self.proposed_batch_fixture()
        self.write_json(self.batch + "followups/2026-11-22/records.json", {"new_sources": [{"id": "S-B04-002"}]})
        self.write_json(self.batch + "questions.json", [{"id": "Q09-01", "status": "回答あり", "claim_ids": ["C-B04-001"], "source_ids": ["S-B04-001"]}])
        status, result = self.run_validation()
        self.assertEqual(status, 0, result)
        self.assertEqual(result["batches"]["B04"]["effective_counts"]["S"], 2)
        self.assertEqual(result["management"]["observed_main"], self.policy["baseline_commit"])
        self.assertEqual(result["management"]["main_status_counts"], {"限定的回答": 1, "未着手": 1})

    def test_proposed_records_cannot_advance_main_state_counts_or_paths(self):
        folder, register, progress = self.proposed_batch_fixture()
        for field, expected in [("status", "question_status_mismatch"), ("count", "progress_count_mismatch"), ("path", "management_path_missing")]:
            with self.subTest(field=field):
                current_register = json.loads(json.dumps(register))
                current_progress = json.loads(json.dumps(progress))
                if field == "status":
                    current_register["questions"][1]["main_status"] = "限定的回答"
                    current_progress["main_question_status_counts"] = {"限定的回答": 2}
                    current_progress["batches"][1]["main_question_status_counts"] = {"限定的回答": 1}
                elif field == "count":
                    current_progress["batches"][1]["record_counts"] = {"sources": 1, "claims": 1}
                else:
                    current_register["questions"][1]["evidence_path"] = folder + "questions.json"
                    current_progress["batches"][1]["main_entry"] = folder + "questions.json"
                    current_progress["batches"][1]["deliverables"] = [folder + "claims.json"]
                self.write_json("docs/research/question-register.json", current_register)
                self.write_json("docs/research/progress.json", current_progress)
                self.assert_fails_with(expected)

    def test_main_observation_is_required_consistent_and_available(self):
        self.management_fixture()
        path = "docs/research/question-register.json"
        original = json.loads((self.root / path).read_text())
        for observed in (None, "0" * 40, "HEAD"):
            with self.subTest(observed=observed):
                register = dict(original, observed_main=observed)
                self.write_json(path, register)
                self.assert_fails_with("main_observation_mismatch")
        progress_path = "docs/research/progress.json"
        progress = json.loads((self.root / progress_path).read_text())
        self.write_json(path, dict(original, observed_main="0" * 40))
        self.write_json(progress_path, dict(progress, observed_main="0" * 40))
        self.assert_fails_with("main_observation_unavailable")

    def test_management_registry_cannot_double_count_a_question(self):
        self.management_fixture()
        path = "docs/research/question-register.json"
        register = json.loads((self.root / path).read_text())
        register["questions"].append(dict(register["questions"][0]))
        self.write_json(path, register)
        self.assert_fails_with("management_question_mismatch")

    def test_proposal_does_not_change_main_question_status(self):
        self.management_fixture()
        path = "docs/research/question-register.json"
        register = json.loads((self.root / path).read_text())
        register["questions"][0]["main_status"] = "調査中"
        self.write_json(path, register)
        self.assert_fails_with("question_status_mismatch")

    def test_claim_reference_fields_reject_missing_or_malformed_values(self):
        cases = [
            ({"id": "C-B04-001"}, "missing_claim_links"),
            ({"id": "C-B04-001", "q": "Q09-01", "sources": ["S-B04-XYZ"]}, "invalid_reference"),
            ({"id": "C-B04-001", "q": "Q09-001", "sources": ["S-B04-001"]}, "invalid_question"),
        ]
        for row, expected in cases:
            with self.subTest(expected=expected):
                self.write_json(self.batch + "claims.json", [row])
                self.assert_fails_with(expected)

    def test_unrecognized_followup_shape_is_an_error(self):
        for content in ([], {"new_claimz": []}):
            with self.subTest(content=content):
                self.write_json(self.batch + "followups/2026-11-22/records.json", content)
                self.assert_fails_with("invalid_followup_shape")

    def test_incomplete_questions_cannot_be_marked_research_complete(self):
        self.management_fixture()
        path = "docs/research/progress.json"
        progress = json.loads((self.root / path).read_text())
        progress["batches"][0]["research_complete"] = True
        self.write_json(path, progress)
        self.assert_fails_with("research_completion_conflict")

    def test_reviewed_markdown_hash_detects_later_unintended_changes(self):
        for item in self.policy["allowed_existing_changes"]:
            if item["path"] == "README.md":
                item["approved_sha256"] = hashlib.sha256((self.root / "README.md").read_bytes()).hexdigest()
        self.write_json("policy.json", self.policy)
        self.write("README.md", "All original research has been verified.\n")
        self.assert_fails_with("approved_change_hash_mismatch")

    def archive_fixture(self):
        source = "research/archives/B00-original/original/sources.json"
        manifest_path = "research/archives/B00-original/manifest.json"
        self.write_json(source, [{"source_id": "S-B00-001"}])
        data = (self.root / source).read_bytes()
        self.write_json(manifest_path, {"batch": "B00", "source_file_count": 1,
            "counts": {"restored_byte_identical": 1}, "records": [{"path_in_bundle": "sources.json", "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data), "decision": "restored_byte_identical", "restored_or_existing_path": source}]})
        self.policy["partial_batches"]["B00"] = {"reason": "Partial historical archive"}
        self.policy["archive_catalogs"] = [{"batch": "B00", "root": "research/archives/B00-original",
            "manifest": manifest_path, "manifest_sha256": hashlib.sha256((self.root / manifest_path).read_bytes()).hexdigest(),
            "catalogs": [{"path": source, "prefix": "S", "id_field": "source_id"}]}]
        self.policy["allowed_new_paths"].append("research/archives/B00-original/**")
        self.policy["historical_paths"].append({"pattern": "research/archives/*/original/**", "reason": "Preserved archive"})
        self.write_json("policy.json", self.policy)
        self.write_json(self.batch + "claims.json", [{"id": "C-B04-001", "q": "Q09-01", "sources": ["S-B00-001"]}])
        return source, manifest_path

    def test_verified_archive_resolves_reference_without_becoming_current_record(self):
        self.archive_fixture()
        status, result = self.run_validation()
        self.assertEqual(status, 0, result)
        self.assertIn("archives", result)
        self.assertEqual(result["archives"]["B00"]["catalog_counts"]["S"], 1)
        self.assertEqual(result["batches"]["B04"]["effective_counts"]["S"], 1)
        self.assertGreater(result["summary"]["archive_reference_occurrences"], 0)
        self.assertFalse(any(issue["code"] == "reference_unverifiable" for issue in result["issues"]), result)

    def test_modified_archived_record_is_not_trusted(self):
        source, _ = self.archive_fixture()
        self.write_json(source, [{"source_id": "S-B00-999"}])
        self.assert_fails_with("archive_file_hash_mismatch")

    def test_followup_uses_archived_base_count_and_cannot_reissue_archived_id(self):
        self.archive_fixture()
        self.policy["allowed_new_paths"].append("research/batches/B00/followups/**")
        self.write_json("policy.json", self.policy)
        path = "research/batches/B00/followups/2026-11-22/records.json"
        self.write_json(path, {"new_sources": [{"id": "S-B00-002"}]})
        status, result = self.run_validation()
        self.assertEqual(status, 0, result)
        self.assertEqual(result["batches"]["B00"]["effective_counts"]["S"], 2)
        self.assertEqual(result["batches"]["B00"]["next_ids"]["S"], "S-B00-003")
        self.assertEqual(result["summary"]["record_definitions"], 4)
        self.write_json(path, {"new_sources": []})
        status, result = self.run_validation()
        self.assertEqual(status, 0, result)
        self.assertEqual(result["batches"]["B00"]["next_ids"]["S"], "S-B00-002")
        self.write_json(path, {"new_sources": [{"id": "S-B00-001"}]})
        self.assert_fails_with("duplicate_id")

    def test_observed_legacy_main_counts_combine_verified_archive_and_merged_followup(self):
        self.archive_fixture()
        self.policy["allowed_new_paths"].append("research/batches/B00/followups/**")
        self.policy["batch_chapters"]["B00"] = []
        self.write_json("policy.json", self.policy)
        path = "research/batches/B00/followups/2026-11-22/records.json"
        self.write_json(path, {"new_sources": [{"id": "S-B00-002"}]})
        subprocess.run(["git", "add", "research/batches/B00"], cwd=self.root, check=True)
        subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", "legacy batch followup"], cwd=self.root, check=True)
        observed = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=self.root, text=True).strip()
        self.management_fixture()
        for target in ("docs/research/question-register.json", "docs/research/progress.json"):
            document = json.loads((self.root / target).read_text())
            document["observed_main"] = observed
            if "batches" in document:
                document["batches"].append({"batch": "B00", "chapters": [], "owns_initial_questions": True,
                    "question_count": 0, "main_question_status_counts": {}, "record_counts": {"sources": 2},
                    "main_entry": path, "deliverables": [], "research_complete": False})
            self.write_json(target, document)
        status, result = self.run_validation()
        self.assertEqual(status, 0, result)

    def test_missing_id_in_verified_archive_is_an_error(self):
        self.archive_fixture()
        self.write_json(self.batch + "claims.json", [{"id": "C-B04-001", "q": "Q09-01", "sources": ["S-B00-999"]}])
        self.assert_fails_with("missing_reference")

    def test_archive_manifest_change_cannot_hide_modified_record(self):
        source, manifest_path = self.archive_fixture()
        self.write_json(source, [{"source_id": "S-B00-999"}])
        manifest = json.loads((self.root / manifest_path).read_text())
        manifest["records"][0]["sha256"] = hashlib.sha256((self.root / source).read_bytes()).hexdigest()
        self.write_json(manifest_path, manifest)
        self.assert_fails_with("archive_manifest_hash_mismatch")

    def test_archive_id_style_can_be_declared_without_renumbering_original(self):
        source, manifest_path = self.archive_fixture()
        self.write_json(source, [{"source_id": "FIG-B00-001"}])
        data = (self.root / source).read_bytes()
        manifest = json.loads((self.root / manifest_path).read_text())
        manifest["records"][0].update(sha256=hashlib.sha256(data).hexdigest(), bytes=len(data))
        self.write_json(manifest_path, manifest)
        config = self.policy["archive_catalogs"][0]
        config["manifest_sha256"] = hashlib.sha256((self.root / manifest_path).read_bytes()).hexdigest()
        config["catalogs"][0].update(prefix="F", id_pattern=r"FIG-B00-\d{3}")
        self.write_json("policy.json", self.policy)
        self.write_json(self.batch + "claims.json", [{"id": "C-B04-001", "q": "Q09-01", "sources": ["S-B04-001"]}])
        status, result = self.run_validation()
        self.assertEqual(status, 0, result)
        self.assertEqual(result["archives"]["B00"]["catalog_counts"]["F"], 1)

    def test_every_accepted_question_alias_checks_batch_ownership(self):
        self.write("docs/research/01-book-outline.md", "| Q09-01 | A question |\n| Q10-01 | Another question |\n")
        self.policy["expected_question_count"] = 2
        self.write_json("policy.json", self.policy)
        for question_fields in ({"question_ids": ["Q10-01"]}, {"question_id": "Q10-01"}, {"q": "Q09-01", "question_ids": ["Q10-01"]}):
            with self.subTest(question_fields=question_fields):
                self.write_json(self.batch + "claims.json", [{"id": "C-B04-001", "sources": ["S-B04-001"], **question_fields}])
                self.assert_fails_with("question_outside_batch")


if __name__ == "__main__":
    unittest.main()
