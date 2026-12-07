import json
import tempfile
import unittest
from pathlib import Path

from runtime.source_library import search_registry
from runtime.handlers import knowledge_library_retrieval
from runtime.worker import run_once
from runtime.task_queue import connect, enqueue, get_task


class SourceLibraryTests(unittest.TestCase):
    def test_domain_retrieval_preserves_candidate_status_and_terms(self):
        result = search_registry({"domains": ["crypto_spot"], "limit": 20})
        self.assertGreaterEqual(result["results_count"], 1)
        ids = {item["source_id"] for item in result["results"]}
        self.assertIn("SRC-BINANCE-001", ids)
        for item in result["results"]:
            self.assertIn(item["review_state"], {
                "candidate_unreviewed", "metadata_checked",
                "rights_reviewed", "approved_for_research",
            })
            self.assertTrue(item["license_or_terms"])

    def test_approved_only_does_not_promote_candidates(self):
        result = search_registry({"domains": ["crypto_spot"], "approved_only": True})
        self.assertEqual(result["results_count"], 0)

    def test_query_retrieves_market_data_sources(self):
        result = search_registry({"source_query": "crypto market data", "limit": 20})
        ids = {item["source_id"] for item in result["results"]}
        self.assertIn("SRC-MASSIVE-001", ids)
        self.assertIn("SRC-BINANCE-001", ids)

    def test_handler_emits_source_ids_and_urls_as_provenance(self):
        output = knowledge_library_retrieval({"source_ids": ["SRC-MASSIVE-001"]})
        data = json.loads(output.content)
        self.assertEqual(data["results_count"], 1)
        self.assertIn("SRC-MASSIVE-001", data["results"][0]["source_id"])
        self.assertTrue(output.provenance)

    def test_worker_executes_registry_retrieval_as_knowledge_role(self):
        with tempfile.TemporaryDirectory() as tmp:
            db_path = str(Path(tmp) / "queue.sqlite")
            db = connect(db_path)
            try:
                task = {
                    "task_id": "TASK-LIBRARY-001", "project_id": "MSI",
                    "agent_role": "knowledge", "question": "Find crypto market data sources",
                    "scope": "Local registry metadata only",
                    "expected_artifact": "source shortlist",
                    "acceptance_criteria": ["source IDs and review states are preserved"],
                    "as_of_utc": "2026-12-07T00:00:00Z", "status": "queued",
                    "approval_gates": [], "task_type": "KNOWLEDGE_LIBRARY_RETRIEVAL",
                    "source_query": "crypto market data", "limit": 20,
                }
                enqueue(db, task, "library-test-1")
            finally:
                db.close()
            result = run_once(db_path, "knowledge-worker", "knowledge", {
                "KNOWLEDGE_LIBRARY_RETRIEVAL": knowledge_library_retrieval,
            })
            self.assertEqual(result["status"], "review_required")
            db = connect(db_path)
            try:
                self.assertEqual(get_task(db, "TASK-LIBRARY-001")["status"], "review_required")
            finally:
                db.close()


    def test_simons_seed_sources_are_discoverable_but_remain_candidates(self):
        result = search_registry({"source_query": "Simons", "limit": 20})
        ids = {item["source_id"] for item in result["results"]}
        self.assertIn("SRC-SIMONS-TESTIMONY-001", ids)
        self.assertIn("SRC-MIT-SIMONS-001", ids)
        states = {item["source_id"]: item["review_state"] for item in result["results"]}
        self.assertEqual(states["SRC-SIMONS-TESTIMONY-001"], "candidate_unreviewed")
        self.assertEqual(states["SRC-MIT-SIMONS-001"], "candidate_unreviewed")
        self.assertEqual(states["SRC-SIMONS-FOUNDATION-001"], "candidate_unreviewed")
        self.assertEqual(states["SRC-AIP-SIMONS-ORAL-HISTORY-001"], "metadata_checked_content_unreviewed")
        self.assertEqual(states["SRC-SIMONS-JIC-INTERVIEW-2023-001"], "metadata_checked_content_unreviewed")


    def test_archival_and_practitioner_interviews_are_searchable_with_explicit_review_state(self):
        aip = search_registry({"source_ids": ["SRC-AIP-SIMONS-ORAL-HISTORY-001"]})
        ssrn = search_registry({"source_ids": ["SRC-SIMONS-JIC-INTERVIEW-2023-001"]})
        self.assertEqual(aip["results_count"], 1)
        self.assertEqual(ssrn["results_count"], 1)
        self.assertEqual(aip["results"][0]["review_state"], "metadata_checked_content_unreviewed")
        self.assertEqual(ssrn["results"][0]["review_state"], "metadata_checked_content_unreviewed")
        self.assertIn("reuse terms", aip["results"][0]["license_or_terms"].lower())
        self.assertIn("access conditions", aip["results"][0]["license_or_terms"].lower())
        self.assertIn("all rights reserved", ssrn["results"][0]["license_or_terms"].lower())

    def test_invalid_limit_and_empty_query_are_rejected(self):
        with self.assertRaises(ValueError):
            search_registry({"source_query": "crypto", "limit": 0})
        with self.assertRaises(ValueError):
            search_registry({})


if __name__ == "__main__":
    unittest.main()
