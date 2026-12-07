import tempfile
import unittest
import base64
import hashlib
import json
from pathlib import Path
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from runtime.review_signatures import canonical_payload_bytes, public_key_fingerprint

from runtime.task_queue import (
    connect, enqueue, claim_next, transition, get_task, list_events, complete_with_artifact, get_artifact, accept_review, enqueue_handoff, finalize_signed_review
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
        with self.assertRaises(PermissionError):
            accept_review(self.db, "TASK-PARENT", "ART-PARENT", "validator", "validation", "PASS", "unsigned review")
        self.assertIsNone(claim_next(self.db, "worker-b", "knowledge"))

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
        with self.assertRaises(PermissionError):
            accept_review(self.db, "TASK-TEST-001", "ART-TERM", "validator", "validation", "PASS", "unsigned review")
        with self.assertRaises(ValueError):
            transition(self.db, "TASK-TEST-001", "completed", "worker-a")
        self.assertEqual(get_task(self.db, "TASK-TEST-001")["status"], "review_required")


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
        with self.assertRaises(PermissionError):
            accept_review(self.db, "TASK-TEST-001", "ART-1", "validator-b", "validation", "PASS", "unsigned independent check")
        self.assertEqual(get_task(self.db, "TASK-TEST-001")["status"], "review_required")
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
        with self.assertRaises(PermissionError):
            accept_review(self.db, "TASK-PARENT", "ART-PARENT", "validator", "validation", "PASS", "unsigned review")
        self.assertIsNone(claim_next(self.db, "market-worker", "market"))

    def test_reviewed_handoff_creates_role_scoped_child_task(self):
        parent = task("TASK-PARENT")
        enqueue(self.db, parent, "parent-key")
        claim_next(self.db, "knowledge-worker", "knowledge")
        complete_with_artifact(self.db, "TASK-PARENT", "ART-PARENT", "source review", ["source:SRC-1"], "knowledge-worker")
        with self.assertRaises(PermissionError):
            accept_review(self.db, "TASK-PARENT", "ART-PARENT", "validator-worker", "validation", "PASS", "unsigned review")
        child = task("TASK-MARKET-CHILD")
        child["agent_role"] = "market"
        child["question"] = "Assess market data contract"
        with self.assertRaises(ValueError):
            enqueue_handoff(self.db, "TASK-PARENT", child, "handoff-key")


    def test_signed_review_finalization_is_atomic_bound_and_non_replayable(self):
        target = task("TASK-SIGNED-TARGET")
        enqueue(self.db, target, "signed-target")
        claim_next(self.db, "knowledge-worker", "knowledge")
        complete_with_artifact(
            self.db, target["task_id"], "ART-SIGNED-TARGET",
            "target artifact body", ["source:fixture"], "knowledge-worker",
        )
        target_artifact = get_artifact(self.db, "ART-SIGNED-TARGET")

        review = task("TASK-SIGNED-REVIEW")
        review["agent_role"] = "validation"
        review["task_type"] = "INDEPENDENT_REVIEW"
        review["target_task_id"] = target["task_id"]
        review["target_artifact_id"] = "ART-SIGNED-TARGET"
        review["assigned_reviewer_identity"] = "human-reviewer-1"
        review["criteria_checks"] = [{
            "criterion": "task is auditable",
            "outcome": "PASS",
            "rationale": "Artifact and provenance are structurally present.",
            "evidence_references": ["artifact:ART-SIGNED-TARGET"],
        }]
        enqueue(self.db, review, "signed-review")
        claim_next(self.db, "validation-worker", "validation")
        report = {
            "target_task_id": target["task_id"],
            "target_artifact_id": "ART-SIGNED-TARGET",
            "target_artifact_sha256": target_artifact["content_sha256"],
            "decision": "PASS",
        }
        complete_with_artifact(
            self.db, review["task_id"], "ART-SIGNED-REVIEW",
            json.dumps(report, sort_keys=True), ["source:fixture"], "validation-worker",
        )
        review_artifact = get_artifact(self.db, "ART-SIGNED-REVIEW")

        private = Ed25519PrivateKey.generate()
        public = private.public_key()
        pem = public.public_bytes(
            serialization.Encoding.PEM,
            serialization.PublicFormat.SubjectPublicKeyInfo,
        ).decode("ascii")
        fingerprint = public_key_fingerprint(public)
        payload = {
            "protocol_version": "1.0",
            "review_id": "REVIEW-UNIQUE-001",
            "reviewer_identity": "human-reviewer-1",
            "key_id": "human-key-1",
            "key_fingerprint": fingerprint,
            "decision": "PASS",
            "review_task_id": review["task_id"],
            "target_task_id": target["task_id"],
            "target_artifact_id": "ART-SIGNED-TARGET",
            "artifacts": [
                {"artifact_id": "ART-SIGNED-TARGET", "sha256": target_artifact["content_sha256"]},
                {"artifact_id": "ART-SIGNED-REVIEW", "sha256": review_artifact["content_sha256"]},
            ],
        }
        envelope = {
            "payload": payload,
            "signature_base64": base64.b64encode(
                private.sign(canonical_payload_bytes(payload))
            ).decode("ascii"),
        }
        registry = {
            "schema_version": "1.0",
            "keys": [{
                "key_id": "human-key-1",
                "algorithm": "Ed25519",
                "public_key_pem": pem,
                "fingerprint": fingerprint,
                "status": "active",
                "reviewer_identity": "human-reviewer-1",
                "reviewer_role": "human_reviewer",
            }],
        }
        result = finalize_signed_review(
            self.db, review["task_id"], target["task_id"],
            "ART-SIGNED-TARGET", "ART-SIGNED-REVIEW", envelope, registry,
        )
        self.assertEqual(result["target_status"], "completed")
        self.assertEqual(get_task(self.db, target["task_id"])["status"], "completed")
        self.assertEqual(get_task(self.db, review["task_id"])["status"], "completed")
        receipt = self.db.execute(
            "SELECT decision,signature_sha256 FROM signed_reviews WHERE review_id=?",
            ("REVIEW-UNIQUE-001",),
        ).fetchone()
        self.assertEqual(receipt["decision"], "PASS")
        with self.assertRaisesRegex(ValueError, "must both be review_required"):
            finalize_signed_review(
                self.db, review["task_id"], target["task_id"],
                "ART-SIGNED-TARGET", "ART-SIGNED-REVIEW", envelope, registry,
            )

    def test_handoff_rejected_before_parent_pass_review(self):
        parent = task("TASK-PARENT")
        enqueue(self.db, parent, "parent-key")
        child = task("TASK-MARKET-CHILD")
        child["agent_role"] = "market"
        with self.assertRaises(ValueError):
            enqueue_handoff(self.db, "TASK-PARENT", child, "handoff-key")


if __name__ == "__main__":
    unittest.main()
