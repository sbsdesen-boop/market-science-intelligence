import json
import tempfile
import unittest
from pathlib import Path

from runtime.handlers import (
    source_metadata_review, provenance_register, market_data_contract_review
)
from runtime.models import WorkerOutput
from runtime.worker import run_once
from runtime.task_queue import connect, enqueue, get_task, get_artifact


class HandlerTests(unittest.TestCase):
    def setUp(self):
        self.source = {
            "source_id": "SRC-TEST-001",
            "provider": "Example provider",
            "dataset": "Metadata-only fixture",
            "retrieved_at_utc": "2026-12-07T00:00:00Z",
            "version_or_terms": "test-v1",
            "rights_status": "UNRESOLVED",
            "storage_classification": "TEST_ONLY",
        }

    def test_worker_and_handlers_share_one_output_type(self):
        from runtime.worker import WorkerOutput as WorkerOutputFromEngine
        self.assertIs(WorkerOutput, WorkerOutputFromEngine)

    def test_source_metadata_review_checks_completeness_without_rights_approval(self):
        output = source_metadata_review({
            "source_references": ["https://example.org/dataset"],
            "source_metadata": self.source,
        })
        self.assertIsInstance(output, WorkerOutput)
        result = json.loads(output.content)
        self.assertEqual(result["completeness"], "PASS")
        self.assertEqual(result["rights_decision"], "NOT_PERFORMED")

    def test_source_metadata_review_rejects_missing_fields(self):
        with self.assertRaises(ValueError):
            source_metadata_review({
                "source_references": ["record:1"],
                "source_metadata": {"source_id": "SRC-1"},
            })

    def test_provenance_register_preserves_unresolved_rights(self):
        output = provenance_register({
            "source_references": ["record:1"],
            "source_metadata": {"source_id": "SRC-1"},
        })
        self.assertEqual(json.loads(output.content)["rights_status"], "UNRESOLVED")

    def test_market_contract_requires_utc_and_explicit_volume_semantics(self):
        contract = {
            "venue": "Example", "market_type": "spot", "symbol": "ABC/USDT",
            "base": "ABC", "quote": "USDT", "interval": "1d",
            "timezone": "UTC", "volume_semantics": "base_asset",
        }
        output = market_data_contract_review({
            "source_references": ["contract:1"], "market_contract": contract,
        })
        self.assertEqual(json.loads(output.content)["data_rows_downloaded"], 0)
        contract["timezone"] = "local"
        with self.assertRaises(ValueError):
            market_data_contract_review({
                "source_references": ["contract:1"], "market_contract": contract,
            })

    def test_worker_executes_allowlisted_handler_and_submits_for_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            db_path = str(Path(tmp) / "queue.sqlite")
            db = connect(db_path)
            try:
                task = {
                    "task_id": "TASK-HANDLER-001", "project_id": "MSI",
                    "agent_role": "knowledge", "question": "Check metadata",
                    "scope": "Unit test", "expected_artifact": "metadata review",
                    "acceptance_criteria": ["metadata completeness checked"],
                    "as_of_utc": "2026-12-07T00:00:00Z", "status": "queued",
                    "approval_gates": [], "task_type": "SOURCE_METADATA_REVIEW",
                    "source_references": ["record:1"], "source_metadata": self.source,
                }
                enqueue(db, task, "handler-test-1")
            finally:
                db.close()
            result = run_once(db_path, "knowledge-worker", "knowledge", {
                "SOURCE_METADATA_REVIEW": source_metadata_review,
            })
            self.assertEqual(result["status"], "review_required")
            db = connect(db_path)
            try:
                row = get_task(db, "TASK-HANDLER-001")
                self.assertEqual(row["status"], "review_required")
                artifact_id = json.loads(row["payload_json"])["output_artifact_ids"][0]
                self.assertIsNotNone(get_artifact(db, artifact_id))
            finally:
                db.close()


if __name__ == "__main__":
    unittest.main()
