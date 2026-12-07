#!/usr/bin/env python3
"""Run a bounded metadata-only MSI queue pilot; never collect market/social data."""
import json
import tempfile
from pathlib import Path
import sys
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from runtime.task_queue import connect, enqueue, claim_next, complete_with_artifact, transition, list_events, accept_review
from runtime.role_contracts import require_role, require_independent_reviewer
schema = json.loads((ROOT / "schemas/agent-task.schema.json").read_text(encoding="utf-8"))
validator = Draft202012Validator(schema, format_checker=FormatChecker())

def task(task_id, role, question, artifact, parent=None):
    row = {
        "task_id": task_id,
        "project_id": "MSI",
        "agent_role": role,
        "requested_by": "MSI project owner",
        "question": question,
        "scope": "Metadata-only queue plumbing dry run; no external collection or paid access.",
        "allowed_source_classes": ["Versioned MSI repository records"],
        "input_record_ids": [],
        "source_references": [],
        "expected_artifact": artifact,
        "acceptance_criteria": ["Output is persisted with provenance", "No unsupported research claim"],
        "as_of_utc": "2026-12-07T00:00:00Z",
        "date_range_utc": None,
        "approval_gates": [],
        "status": "queued",
        "output_artifact_ids": [],
        "limitations": ["Dry run only; not a scientific result"],
        "unresolved_questions": []
    }
    if parent:
        row["parent_task_id"] = parent
    errors = list(validator.iter_errors(row))
    if errors:
        raise ValueError(f"{task_id} schema errors: {[e.message for e in errors]}")
    return row

def main():
    with tempfile.TemporaryDirectory() as tmp:
        db = connect(Path(tmp) / "pilot.sqlite")
        try:
            tasks = [
                task("TASK-MSI-PILOT-K", "knowledge", "Verify the schema and existing task ledger contract.", "ART-MSI-PILOT-K"),
                task("TASK-MSI-PILOT-M", "market", "Confirm market-data scope remains metadata-only and no OHLCV claim is made.", "ART-MSI-PILOT-M", "TASK-MSI-PILOT-K"),
                task("TASK-MSI-PILOT-V", "validation", "Independently review the dry-run artifacts and gate.", "ART-MSI-PILOT-V", "TASK-MSI-PILOT-M"),
            ]
            for row in tasks:
                enqueue(db, row, "pilot:" + row["task_id"])
            require_role("knowledge", "SCHEMA_LEDGER_AUDIT")
            require_role("market", "MARKET_DATA_CONTRACT_REVIEW")

            k = claim_next(db, "knowledge-worker", "knowledge")
            assert k["task_id"] == "TASK-MSI-PILOT-K"
            complete_with_artifact(db, k["task_id"], "ART-MSI-PILOT-K",
                "Existing WF-2026-001 ledger: 11 task records passed Draft 2020-12 schema validation.",
                ["schemas/agent-task.schema.json", "agents/workflows/WF-2026-001-task-ledger.json"],
                "knowledge-worker")
            accept_review(db, k["task_id"], "ART-MSI-PILOT-K", "validation-reviewer", "validation", "PASS", "Schema and ledger evidence inspected.")

            m = claim_next(db, "market-worker", "market")
            assert m["task_id"] == "TASK-MSI-PILOT-M"
            complete_with_artifact(db, m["task_id"], "ART-MSI-PILOT-M",
                "Metadata-only boundary confirmed. No OHLCV rows downloaded or analyzed; no market finding asserted.",
                ["docs/SUPERVISED_PILOT_001.md", "markets/PUBLIC_ATTENTION_MARKET_DATA_CONTRACT.md"],
                "market-worker")
            accept_review(db, m["task_id"], "ART-MSI-PILOT-M", "validation-reviewer", "validation", "PASS", "Metadata-only scope and provenance inspected.")

            v = claim_next(db, "validation-review-queue", "validation")
            assert v["task_id"] == "TASK-MSI-PILOT-V"
            transition(db, v["task_id"], "review_required", "validation-review-queue",
                       {"reason":"Distinct human reviewer and signed review artifact required."})
            try:
                require_independent_reviewer("market", "validation", "market-worker", "market-worker")
            except PermissionError:
                independence_guard = "PASS: same-identity self-review rejected"
            else:
                raise AssertionError("independence guard failed to reject self-review")

            statuses = {task_id: db.execute("SELECT status FROM tasks WHERE task_id=?", (task_id,)).fetchone()["status"]
                        for task_id in ("TASK-MSI-PILOT-K", "TASK-MSI-PILOT-M", "TASK-MSI-PILOT-V")}
            assert len(list_events(db, "TASK-MSI-PILOT-K")) == 3
            assert len(list_events(db, "TASK-MSI-PILOT-M")) == 3
            assert len(list_events(db, "TASK-MSI-PILOT-V")) == 3
            print(json.dumps({
                "pilot": "MSI-SUPERVISED-PILOT-001",
                "mode": "metadata_only_dry_run",
                "schema_validation": "PASS",
                "knowledge": "PASS",
                "market": "PASS",
                "queue_handoff": "PASS",
                "independence_guard": independence_guard,
                "task_statuses": statuses,
                "validation_gate": "OPEN — distinct human reviewer required",
                "data_collection": "NOT PERFORMED",
                "scientific_hypothesis_test": "NOT PERFORMED"
            }, indent=2))
        finally:
            db.close()

if __name__ == "__main__":
    main()
