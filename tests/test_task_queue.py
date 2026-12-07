import tempfile
import unittest
from pathlib import Path

from runtime.task_queue import (
    connect, enqueue, claim_next, transition, get_task, list_events, complete_with_artifact, get_artifact, accept_review, enqueue_handoff
)


def task(task_id="TASK-TEST-001", deps=None):
    return {
        "task_id": task_id,
        "project_id": "MSI",
        "agent_role": "knowledge",
        "question": "Test task",
        "scope": "Unit test only",
        "expected_artifact": "test artifact",
        "acceptance_criteria": ["task is auditable"],
        "as_of_utc": "2026-12-07T00:00:00Z",
        "status": "queued",
        "approval_gates": [],
        "depends_on_task_ids": deps or []
    }


class QueueTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = connect(Path(self.tmp.name) / "queue.sqlite")

    def tearDown(self):
        self.db.close()
        self.tmp.cleanup()

    def test_enqueue_validates_full_task_schema(self):
        invalid = task()
        invalid["unexpected_field"] = "must not be accepted"
        with self.assertRaisesRegex(ValueError, "schema validation failed"):
            enqueue(self.db, invalid, "invalid-schema")

    def test_enqueue_rejects_task_type_outside_role_contract(self):
        invalid = task()
        invalid["task_type"] = "INDEPENDENT_REVIEW"
        invalid["target_task_id"] = "TASK-RESEARCH-001"
        invalid["target_artifact_id"] = "ART-RESEARCH-001"
        invalid["criteria_checks"] = [{
            "criterion": "task is auditable",
            "outcome": "PASS",
            "rationale": "Schema-valid review fixture for role authorization.",
            "evidence_references": ["artifact:ART-RESEARCH-001"],
        }]
        with self.assertRaises(PermissionError):
            enqueue(self.db, invalid, "wrong-role-task-type")

    def test_enqueue_and_claim(self):
        enqueue(self.db, task(), "idem-1")
        claimed = claim_next(self.db, "worker-a", "knowledge")
        self.assertEqual(claimed["status"], "in_progress")
        self.assertEqual(claimed["attempt_count"], 1)
        self.assertEqual(claimed["lease_owner"], "worker-a")

    def test_idempotency_key_is_unique(self):
        enqueue(self.db, task(), "same-key")
        with self.assertRaises(Exception):
            enqueue(self.db, task("TASK-TEST-002"), "same-key")

    def test_dependencies_block_claim(self):
        enqueue(self.db, task("TASK-PARENT"), "parent")
        enqueue(self.db, task("TASK-CHILD", ["TASK-PARENT"]), "child")
        claimed = claim_next(self.db, "worker-a", "knowledge")
        self.assertEqual(claimed["task_id"], "TASK-PARENT")
        self.assertIsNone(claim_next(self.db, "worker-b", "knowledge"))
        complete_with_artifact(self.db, "TASK-PARENT", "ART-PARENT", "parent done", ["test"], "worker-a")
        accept_review(self.db, "TASK-PARENT", "ART-PARENT", "validator", "validation", "PASS", "parent verified")
        claimed_child = claim_next(self.db, "worker-b", "knowledge")
        self.assertEqual(claimed_child["task_id"], "TASK-CHILD")

    def test_invalid_transition_rejected(self):
        enqueue(self.db, task(), "idem-1")
        with self.assertRaises(ValueError):
            transition(self.db, "TASK-TEST-001", "completed", "worker-a")

    def test_event_log_is_append_only(self):
        enqueue(self.db, task(), "idem-1")
        with self.assertRaises(Exception):
            self.db.execute("DELETE FROM task_events")
        self.assertEqual(len(list_events(self.db, "TASK-TEST-001")), 1)

    def test_completed_task_is_terminal(self):
        enqueue(self.db, task(), "idem-1")
        claim_next(self.db, "worker-a", "knowledge")
        complete_with_artifact(self.db, "TASK-TEST-001", "ART-TERM", "done", ["test"], "worker-a")
        accept_review(self.db, "TASK-TEST-001", "ART-TERM", "validator", "validation", "PASS", "verified")
        with self.assertRaises(ValueError):
            transition(self.db, "TASK-TEST-001", "queued", "worker-a")
        self.assertEqual(get_task(self.db, "TASK-TEST-001")["status"], "completed")


    def test_completion_requires_artifact_and_provenance(self):
        enqueue(self.db, task(), "idem-artifact")
        claim_next(self.db, "worker-a", "knowledge")
        with self.assertRaises(ValueError):
            complete_with_artifact(self.db, "TASK-TEST-001", "ART-1", "result", [], "worker-a")
        result = complete_with_artifact(
            self.db, "TASK-TEST-001", "ART-1", "schema validation passed",
            ["schema:agent-task.schema.json"], "worker-a"
        )
        self.assertEqual(result["status"], "review_required")
        with self.assertRaises(PermissionError):
            accept_review(self.db, "TASK-TEST-001", "ART-1", "worker-a", "validation", "PASS", "self review")
        accepted = accept_review(self.db, "TASK-TEST-001", "ART-1", "validator-b", "validation", "PASS", "independent check")
        self.assertEqual(accepted["status"], "completed")
        artifact = get_artifact(self.db, "ART-1")
        self.assertEqual(len(artifact["content_sha256"]), 64)

    def test_parent_task_id_is_lineage_not_an_execution_dependency(self):
        parent = task("TASK-PARENT")
        child = task("TASK-CHILD")
        child["agent_role"] = "market"
        child["parent_task_id"] = "TASK-PARENT"
        enqueue(self.db, parent, "parent-key")
        enqueue(self.db, child, "child-key")
        claim_next(self.db, "worker-a", "knowledge")
        claimed_child = claim_next(self.db, "market-worker", "market")
        self.assertEqual(claimed_child["task_id"], "TASK-CHILD")

    def test_explicit_dependency_blocks_until_parent_completed(self):
        parent = task("TASK-PARENT")
        child = task("TASK-CHILD")
        child["agent_role"] = "market"
        child["parent_task_id"] = "TASK-PARENT"
        child["depends_on_task_ids"] = ["TASK-PARENT"]
        enqueue(self.db, parent, "parent-key")
        enqueue(self.db, child, "child-key")
        claim_next(self.db, "worker-a", "knowledge")
        self.assertIsNone(claim_next(self.db, "market-worker", "market"))
        complete_with_artifact(self.db, "TASK-PARENT", "ART-PARENT", "parent done", ["test"], "worker-a")
        accept_review(self.db, "TASK-PARENT", "ART-PARENT", "validator", "validation", "PASS", "parent verified")
        claimed_child = claim_next(self.db, "market-worker", "market")
        self.assertEqual(claimed_child["task_id"], "TASK-CHILD")

    def test_reviewed_handoff_creates_role_scoped_child_task(self):
        parent = task("TASK-PARENT")
        enqueue(self.db, parent, "parent-key")
        claim_next(self.db, "knowledge-worker", "knowledge")
        complete_with_artifact(self.db, "TASK-PARENT", "ART-PARENT", "source review", ["source:SRC-1"], "knowledge-worker")
        accept_review(self.db, "TASK-PARENT", "ART-PARENT", "validator-worker", "validation", "PASS", "source record structurally checked")
        child = task("TASK-MARKET-CHILD")
        child["agent_role"] = "market"
        child["question"] = "Assess market data contract"
        created = enqueue_handoff(self.db, "TASK-PARENT", child, "handoff-key")
        payload = __import__("json").loads(created["payload_json"])
        self.assertEqual(payload["parent_task_id"], "TASK-PARENT")
        self.assertEqual(payload["depends_on_task_ids"], ["TASK-PARENT"])
        claimed = claim_next(self.db, "market-worker", "market")
        self.assertEqual(claimed["task_id"], "TASK-MARKET-CHILD")

    def test_handoff_rejected_before_parent_pass_review(self):
        parent = task("TASK-PARENT")
        enqueue(self.db, parent, "parent-key")
        child = task("TASK-MARKET-CHILD")
        child["agent_role"] = "market"
        with self.assertRaises(ValueError):
            enqueue_handoff(self.db, "TASK-PARENT", child, "handoff-key")


if __name__ == "__main__":
    unittest.main()
