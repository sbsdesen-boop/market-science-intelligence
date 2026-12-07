import json
import tempfile
import unittest
from pathlib import Path

from runtime.task_queue import connect, enqueue, claim_next, complete_with_artifact, get_task, get_artifact
from runtime.worker import run_once


def envelope(task_id, role, question, criteria):
    return {
        "task_id": task_id,
        "project_id": "MSI",
        "agent_role": role,
        "question": question,
        "scope": "Validation worker integration test",
        "expected_artifact": "auditable result",
        "acceptance_criteria": criteria,
        "as_of_utc": "2026-12-07T00:00:00Z",
        "status": "queued",
        "approval_gates": [],
    }


class IndependentValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db_path = str(Path(self.tmp.name) / "queue.sqlite")
        self.db = connect(self.db_path)

    def tearDown(self):
        self.db.close()
        self.tmp.cleanup()

    def _seed_target_and_review_task(self, outcome="PASS"):
        criteria = ["source references are present", "artifact digest is intact"]
        target = envelope("TASK-RESEARCH-001", "knowledge", "Prepare source audit", criteria)
        target["task_type"] = "SOURCE_METADATA_REVIEW"
        target["source_references"] = ["https://example.org/source"]
        target["source_metadata"] = {
            "source_id": "SRC-1",
            "provider": "Validation test fixture",
            "dataset": "Metadata-only fixture",
            "retrieved_at_utc": "2026-12-07T00:00:00Z",
            "version_or_terms": "fixture-v1",
            "rights_status": "UNRESOLVED",
            "storage_classification": "TEST_ONLY",
        }
        enqueue(self.db, target, "target-idem")
        claim_next(self.db, "knowledge-worker", "knowledge")
        complete_with_artifact(
            self.db, target["task_id"], "ART-RESEARCH-001",
            '{"source_id":"SRC-1","completeness":"PASS"}',
            ["https://example.org/source"], "knowledge-worker"
        )
        review = envelope("TASK-VALIDATION-001", "validation", "Review source audit", [
            "review all target criteria"
        ])
        review.update({
            "task_type": "INDEPENDENT_REVIEW",
            "target_task_id": target["task_id"],
            "target_artifact_id": "ART-RESEARCH-001",
            "criteria_checks": [
                {
                    "criterion": criteria[0], "outcome": outcome,
                    "rationale": "The artifact contains a source reference.",
                    "evidence_references": ["https://example.org/source"],
                },
                {
                    "criterion": criteria[1], "outcome": "PASS",
                    "rationale": "The artifact row includes a stored SHA-256 digest.",
                    "evidence_references": ["artifact:ART-RESEARCH-001"],
                },
            ],
        })
        enqueue(self.db, review, "review-idem")
        return target, review

    def test_validation_worker_emits_report_without_finalizing_tasks(self):
        target, review = self._seed_target_and_review_task()
        result = run_once(self.db_path, "validation-worker", "validation", handlers={})
        self.assertEqual(result["decision"], "PASS")
        self.assertEqual(result["status"], "review_required")
        self.assertEqual(result["finalization"], "PENDING_SIGNED_HUMAN_REVIEW")
        self.assertEqual(get_task(self.db, target["task_id"])["status"], "review_required")
        self.assertEqual(get_task(self.db, review["task_id"])["status"], "review_required")
        review_artifact = get_artifact(self.db, result["artifact_id"])
        self.assertIsNotNone(review_artifact)
        report = json.loads(review_artifact["content"])
        self.assertFalse(report["semantic_truth_claim"])
        self.assertEqual(report["review_scope"], "STRUCTURAL_INTEGRITY_AND_EVIDENCE_LINKAGE_ONLY")

    def test_failed_criterion_is_reported_without_finalizing_target(self):
        target, review = self._seed_target_and_review_task(outcome="FAIL")
        result = run_once(self.db_path, "validation-worker", "validation", handlers={})
        self.assertEqual(result["decision"], "FAIL")
        self.assertEqual(result["status"], "review_required")
        self.assertEqual(get_task(self.db, target["task_id"])["status"], "review_required")
        self.assertEqual(get_task(self.db, review["task_id"])["status"], "review_required")

    def test_fabricated_evidence_reference_blocks_review(self):
        target, review = self._seed_target_and_review_task()
        payload = json.loads(get_task(self.db, review["task_id"])["payload_json"])
        payload["criteria_checks"][0]["evidence_references"] = [
            "https://fabricated.example/not-in-provenance"
        ]
        self.db.execute(
            "UPDATE tasks SET payload_json=? WHERE task_id=?",
            (json.dumps(payload), review["task_id"]),
        )
        result = run_once(self.db_path, "validation-worker", "validation", handlers={})
        self.assertEqual(result["status"], "blocked")
        self.assertEqual(get_task(self.db, target["task_id"])["status"], "review_required")

    def test_validation_worker_cannot_review_own_artifact(self):
        target, review = self._seed_target_and_review_task()
        # Re-assign the target producer to the reviewer identity to simulate a bad queue record.
        payload = json.loads(get_task(self.db, target["task_id"])["payload_json"])
        payload["producer_id"] = "validation-worker"
        self.db.execute("UPDATE tasks SET payload_json=? WHERE task_id=?",
                        (json.dumps(payload), target["task_id"]))
        result = run_once(self.db_path, "validation-worker", "validation", handlers={})
        self.assertEqual(result["status"], "blocked")
        self.assertEqual(get_task(self.db, target["task_id"])["status"], "review_required")


if __name__ == "__main__":
    unittest.main()
