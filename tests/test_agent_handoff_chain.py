import json
import tempfile
import unittest
from pathlib import Path

from runtime.handlers import market_data_contract_review, source_metadata_review
from runtime.task_queue import connect, enqueue, enqueue_handoff, get_task
from runtime.worker import run_once


def envelope(task_id, role, task_type, question, criteria, **extra):
    value = {
        "task_id": task_id,
        "project_id": "MSI",
        "agent_role": role,
        "question": question,
        "scope": "End-to-end supervised role-chain integration test",
        "expected_artifact": "auditable role output",
        "acceptance_criteria": criteria,
        "as_of_utc": "2026-12-07T00:00:00Z",
        "status": "queued",
        "approval_gates": [],
        "task_type": task_type,
    }
    value.update(extra)
    return value


class KnowledgeMarketValidationChainTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db_path = str(Path(self.tmp.name) / "queue.sqlite")
        self.db = connect(self.db_path)

    def tearDown(self):
        self.db.close()
        self.tmp.cleanup()

    def _validation_task(self, task_id, target_id, artifact_id, criteria, checks):
        task = envelope(
            task_id, "validation", "INDEPENDENT_REVIEW",
            "Independently check the previous role artifact",
            ["all declared target criteria have explicit evidence checks"],
            target_task_id=target_id,
            target_artifact_id=artifact_id,
            criteria_checks=checks,
        )
        enqueue(self.db, task, task_id + "-idem")

    def test_knowledge_to_market_to_independent_validation(self):
        source_metadata = {
            "source_id": "SRC-E2E-001",
            "provider": "MSI test fixture",
            "dataset": "Metadata-only fixture",
            "retrieved_at_utc": "2026-12-07T00:00:00Z",
            "version_or_terms": "fixture-v1",
            "rights_status": "UNRESOLVED",
            "storage_classification": "TEST_ONLY",
        }
        knowledge_criteria = [
            "metadata completeness is reported",
            "rights approval is not claimed",
        ]
        knowledge = envelope(
            "TASK-E2E-KNOWLEDGE", "knowledge", "SOURCE_METADATA_REVIEW",
            "Check supplied source metadata without approving terms",
            knowledge_criteria,
            source_references=["fixture:SRC-E2E-001"],
            source_metadata=source_metadata,
        )
        enqueue(self.db, knowledge, "e2e-knowledge")
        knowledge_result = run_once(
            self.db_path, "knowledge-worker", "knowledge",
            {"SOURCE_METADATA_REVIEW": source_metadata_review},
        )
        self.assertEqual(knowledge_result["status"], "review_required")
        knowledge_row = get_task(self.db, knowledge["task_id"])
        knowledge_artifact = json.loads(knowledge_row["payload_json"])["output_artifact_ids"][0]

        self._validation_task(
            "TASK-E2E-VALIDATE-KNOWLEDGE", knowledge["task_id"], knowledge_artifact,
            knowledge_criteria,
            [
                {"criterion": knowledge_criteria[0], "outcome": "PASS",
                 "rationale": "The handler output declares metadata completeness.",
                 "evidence_references": ["artifact:" + knowledge_artifact]},
                {"criterion": knowledge_criteria[1], "outcome": "PASS",
                 "rationale": "The output explicitly states rights_decision=NOT_PERFORMED.",
                 "evidence_references": ["artifact:" + knowledge_artifact]},
            ],
        )
        knowledge_review = run_once(
            self.db_path, "validation-worker", "validation", handlers={},
        )
        self.assertEqual(knowledge_review["decision"], "PASS")
        self.assertEqual(get_task(self.db, knowledge["task_id"])["status"], "review_required")
        self.assertEqual(get_task(self.db, "TASK-E2E-VALIDATE-KNOWLEDGE")["status"], "review_required")

        market = envelope(
            "TASK-E2E-MARKET", "market", "MARKET_DATA_CONTRACT_REVIEW",
            "Must not start before signed review finalization",
            ["market contract declares UTC"],
        )
        with self.assertRaises(ValueError):
            enqueue_handoff(
                self.db, knowledge["task_id"], market, "e2e-market-handoff",
            )



if __name__ == "__main__":
    unittest.main()
