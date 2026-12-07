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


    def test_science_agent_preserves_evidence_categories(self):
        from runtime.handlers import science_evidence_synthesis
        out = science_evidence_synthesis({"source_references":["paper:1"],"evidence_records":[
            {"claim":"A supplied claim","source_reference":"paper:1","evidence_status":"HYPOTHESIS"}]})
        result=json.loads(out.content)
        self.assertEqual(result["findings"][0]["evidence_status"],"HYPOTHESIS")
        self.assertFalse(result["causality_established"])

    def test_news_agent_requires_utc_event_time_and_does_not_claim_causality(self):
        from runtime.handlers import news_event_register
        base={"source_references":["news:1"],"evidence_records":[
            {"claim":"Exchange listing announced","source_reference":"news:1","observed_at_utc":"2026-12-08T10:00:00Z"}]}
        result=json.loads(news_event_register(base).content)
        self.assertEqual(result["events"][0]["price_causality"],"NOT_ESTABLISHED")
        base["evidence_records"][0]["observed_at_utc"]="2026-12-08 10:00"
        with self.assertRaises(ValueError):
            news_event_register(base)

    def test_social_agent_fails_closed_without_permission_and_never_collects(self):
        from runtime.handlers import social_signal_assessment
        base={"source_references":["social:1"],"evidence_records":[
            {"claim":"Public post count increased","source_reference":"social:1"}]}
        with self.assertRaises(PermissionError):
            social_signal_assessment(base)
        base.update({"collection_authorized":True,"source_terms_confirmed":True})
        result=json.loads(social_signal_assessment(base).content)
        self.assertFalse(result["collection_performed"])

    def test_advisor_only_promotes_pass_reviewed_records(self):
        from runtime.handlers import advisor_synthesis
        result=json.loads(advisor_synthesis({"source_references":["artifact:1"],"evidence_records":[
            {"claim":"Validated result","source_reference":"artifact:1","validation_status":"PASS"},
            {"claim":"Unreviewed result","source_reference":"artifact:1","validation_status":"NOT_TESTED"}]}).content)
        self.assertEqual(len(result["records_marked_pass_by_input"]),1)
        self.assertEqual(len(result["unresolved_or_rejected"]),1)


if __name__ == "__main__":
    unittest.main()


    def test_technical_lifecycle_handler_preserves_states_without_threshold_or_prediction(self):
        from runtime.handlers import technical_lifecycle_analysis
        output = technical_lifecycle_analysis({
            "source_references": ["ohlcv:fixture"],
            "lifecycle_observations": [{
                "state": "WEAKENING_OR_EXIT_RISK",
                "observed_at_utc": "2026-12-08T10:00:00Z",
                "timeframe": "15m",
                "features": {"rvol": 2.1, "rsi": 71},
                "source_reference": "ohlcv:fixture",
            }],
        })
        result = json.loads(output.content)
        self.assertEqual(result["lifecycle_observations"][0]["state"], "WEAKENING_OR_EXIT_RISK")
        self.assertFalse(result["prediction_made"])
        self.assertFalse(result["universal_threshold_defined"])

    def test_technical_lifecycle_rejects_unknown_state_or_non_utc_time(self):
        from runtime.handlers import technical_lifecycle_analysis
        base = {"source_references": ["fixture:1"], "lifecycle_observations": [{
            "state": "BUY_NOW", "observed_at_utc": "2026-12-08T10:00:00Z",
            "features": {}, "source_reference": "fixture:1",
        }]}
        with self.assertRaises(ValueError):
            technical_lifecycle_analysis(base)
        base["lifecycle_observations"][0]["state"] = "WATCH"
        base["lifecycle_observations"][0]["observed_at_utc"] = "local time"
        with self.assertRaises(ValueError):
            technical_lifecycle_analysis(base)

    def test_behavioral_hypothesis_requires_falsifiable_fields_and_alternatives(self):
        from runtime.handlers import behavioral_hypothesis_register
        item = {
            "hypothesis_id": "H-1", "mechanism": "attention feedback",
            "measurable_proxy": "timestamped aggregate attention index",
            "expected_direction": "positive association before controls",
            "boundary_conditions": "only in liquid spot pairs",
            "alternative_explanations": ["market-wide volatility"],
            "disconfirmation_test": "no effect in held-out matched controls",
            "source_reference": "paper:1",
        }
        result = json.loads(behavioral_hypothesis_register({
            "source_references": ["paper:1"], "hypotheses": [item],
        }).content)
        self.assertEqual(result["validation_status"], "NOT_TESTED")
        self.assertFalse(result["causality_established"])
        item["alternative_explanations"] = []
        with self.assertRaises(ValueError):
            behavioral_hypothesis_register({"source_references": ["paper:1"], "hypotheses": [item]})

    def test_case_autopsy_preserves_missingness_and_requires_utc_linked_transitions(self):
        from runtime.handlers import case_autopsy_archive
        record = {
            "case_id": "CASE-1", "instrument_id": "KRAKEN:ABC/USD:SPOT",
            "event_class": "INTRADAY_ONLY", "event_at_utc": "2026-12-08T10:00:00Z",
            "price_source_quality": "UNVERIFIED",
            "pre_event_windows": {"24h": "UNAVAILABLE", "1h": {"status": "PRESENT"}},
            "post_event_outcomes": {"24h": "NOT_YET_AVAILABLE"},
            "lifecycle_transitions": [{"state": "WATCH", "observed_at_utc": "2026-12-08T09:00:00Z", "source_reference": "ohlcv:1"}],
        }
        result = json.loads(case_autopsy_archive({"source_references": ["ohlcv:1"], "case_record": record}).content)
        self.assertFalse(result["missing_values_inferred"])
        record["lifecycle_transitions"][0]["observed_at_utc"] = "local"
        with self.assertRaises(ValueError):
            case_autopsy_archive({"source_references": ["ohlcv:1"], "case_record": record})
