import json
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schemas/agent-task.schema.json").read_text(encoding="utf-8"))
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


def base_task(task_type, role):
    return {
        "task_id": "TASK-SCHEMA-001",
        "project_id": "MSI",
        "agent_role": role,
        "question": "Check a bounded research artifact",
        "scope": "Schema unit test",
        "expected_artifact": "structured result",
        "acceptance_criteria": ["record is complete"],
        "as_of_utc": "2026-12-07T00:00:00Z",
        "status": "queued",
        "approval_gates": [],
        "task_type": task_type,
    }


class TaskSchemaTests(unittest.TestCase):
    def assert_valid(self, task):
        errors = list(VALIDATOR.iter_errors(task))
        self.assertEqual(errors, [], "; ".join(e.message for e in errors))

    def test_knowledge_registry_retrieval_task_is_valid(self):
        task = base_task("KNOWLEDGE_LIBRARY_RETRIEVAL", "knowledge")
        task["source_query"] = "crypto market data"
        task["limit"] = 10
        self.assert_valid(task)

    def test_independent_review_task_requires_complete_criteria_checks(self):
        task = base_task("INDEPENDENT_REVIEW", "validation")
        task.update({
            "target_task_id": "TASK-RESEARCH-001",
            "target_artifact_id": "ART-123",
            "criteria_checks": [{
                "criterion": "record is complete",
                "outcome": "PASS",
                "rationale": "All required fields are present.",
                "evidence_references": ["artifact:ART-123"],
            }],
        })
        self.assert_valid(task)

    def test_review_task_missing_target_is_invalid(self):
        task = base_task("INDEPENDENT_REVIEW", "validation")
        task["criteria_checks"] = [{
            "criterion": "record is complete",
            "outcome": "PASS",
            "rationale": "checked",
            "evidence_references": ["artifact:ART-123"],
        }]
        self.assertTrue(list(VALIDATOR.iter_errors(task)))

    def test_market_contract_requires_utc_and_volume_semantics(self):
        task = base_task("MARKET_DATA_CONTRACT_REVIEW", "market")
        task["source_references"] = ["https://example.org/spec"]
        task["market_contract"] = {
            "venue": "Example", "market_type": "spot", "symbol": "ABC/USDT",
            "base": "ABC", "quote": "USDT", "interval": "1d",
            "timezone": "UTC", "volume_semantics": "base_asset",
        }
        self.assert_valid(task)
        task["market_contract"]["timezone"] = "local"
        self.assertTrue(list(VALIDATOR.iter_errors(task)))


    def test_dependency_edges_are_distinct_from_parent_lineage(self):
        task = base_task("KNOWLEDGE_LIBRARY_RETRIEVAL", "knowledge")
        task["source_query"] = "crypto"
        task["parent_task_id"] = "TASK-PARENT-001"
        task["depends_on_task_ids"] = ["TASK-PARENT-001"]
        self.assert_valid(task)

    def test_existing_task_ledger_still_conforms(self):
        ledger = json.loads((ROOT / "agents/workflows/WF-2026-001-task-ledger.json").read_text(encoding="utf-8"))
        for task in ledger.get("tasks", []):
            errors = list(VALIDATOR.iter_errors(task))
            self.assertEqual(errors, [], f"{task.get('task_id')}: {[e.message for e in errors]}")


if __name__ == "__main__":
    unittest.main()
