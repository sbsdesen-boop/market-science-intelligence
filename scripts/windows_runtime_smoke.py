#!/usr/bin/env python3
"""Windows-only end-to-end smoke test for the PowerShell supervised worker path."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable
DB_DIR = ROOT / "runtime_state"
CONFIG = ROOT / "config" / "worker-identities.local.json"
RUN_WORKER = ROOT / "scripts" / "run_worker_once.ps1"
ENQUEUE = ROOT / "scripts" / "enqueue_task.py"
HANDOFF = ROOT / "scripts" / "enqueue_handoff.py"


def run(args: list[str], *, expect_success: bool = True) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(args, cwd=ROOT, text=True, capture_output=True)
    if expect_success and result.returncode != 0:
        raise RuntimeError(
            f"Command failed ({result.returncode}): {args}\n"
            f"STDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}"
        )
    if not expect_success and result.returncode == 0:
        raise AssertionError(f"Command unexpectedly succeeded: {args}\n{result.stdout}")
    return result


def task(task_id: str, role: str, task_type: str, question: str,
         criteria: list[str], **extra: object) -> dict:
    payload = {
        "task_id": task_id,
        "project_id": "MSI",
        "agent_role": role,
        "question": question,
        "scope": "Windows PowerShell supervised runtime smoke test",
        "expected_artifact": "artifact with SHA-256 and provenance",
        "acceptance_criteria": criteria,
        "as_of_utc": "2026-12-07T00:00:00Z",
        "status": "queued",
        "approval_gates": [],
        "task_type": task_type,
    }
    payload.update(extra)
    return payload


def write_json(path: Path, value: dict) -> None:
    path.write_text(json.dumps(value, indent=2), encoding="utf-8")


def enqueue(db: Path, payload: dict, key: str) -> None:
    with tempfile.TemporaryDirectory(dir=DB_DIR) as tmp:
        task_path = Path(tmp) / (payload["task_id"] + ".json")
        write_json(task_path, payload)
        run([PYTHON, str(ENQUEUE), "--db", str(db), "--task", str(task_path),
             "--idempotency-key", key])


def worker(worker_id: str, db: Path) -> str:
    result = run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
                  str(RUN_WORKER), "-WorkerId", worker_id, "-Database", str(db),
                  "-Config", str(CONFIG)])
    return result.stdout.strip()


def read_task(db_path: Path, task_id: str) -> dict:
    import sqlite3
    db = sqlite3.connect(str(db_path))
    db.row_factory = sqlite3.Row
    try:
        row = db.execute("SELECT * FROM tasks WHERE task_id=?", (task_id,)).fetchone()
        if row is None:
            raise AssertionError(f"Missing task: {task_id}")
        return dict(row)
    finally:
        db.close()


def payload_for(db_path: Path, task_id: str) -> dict:
    return json.loads(read_task(db_path, task_id)["payload_json"])


def artifact_for(db_path: Path, task_id: str) -> str:
    payload = payload_for(db_path, task_id)
    ids = payload.get("output_artifact_ids", [])
    if len(ids) != 1:
        raise AssertionError(f"Expected one artifact for {task_id}, got {ids}")
    return ids[0]


def validation_task(task_id: str, target_id: str, artifact_id: str,
                    criteria: list[str], rationales: list[str]) -> dict:
    checks = [{
        "criterion": criterion,
        "outcome": "PASS",
        "rationale": rationale,
        "evidence_references": ["artifact:" + artifact_id],
    } for criterion, rationale in zip(criteria, rationales, strict=True)]
    return task(
        task_id, "validation", "INDEPENDENT_REVIEW",
        "Review the target artifact's declared acceptance criteria",
        ["all target criteria are explicitly checked"],
        target_task_id=target_id,
        target_artifact_id=artifact_id,
        criteria_checks=checks,
    )


def main() -> int:
    if sys.platform != "win32":
        raise SystemExit("This smoke test must run on Windows.")
    if not CONFIG.exists():
        raise FileNotFoundError(CONFIG)
    DB_DIR.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(dir=DB_DIR) as tmp:
        db = Path(tmp) / "windows-smoke.sqlite"

        # A wrong-role worker must not claim the Knowledge task.
        knowledge_criteria = [
            "metadata completeness is reported",
            "rights approval is not claimed",
        ]
        knowledge = task(
            "TASK-WINSMOKE-KNOWLEDGE", "knowledge", "SOURCE_METADATA_REVIEW",
            "Check fixture source metadata without approving rights",
            knowledge_criteria,
            source_references=["fixture:SRC-WINSMOKE-001"],
            source_metadata={
                "source_id": "SRC-WINSMOKE-001",
                "provider": "MSI Windows smoke fixture",
                "dataset": "Metadata-only test fixture",
                "retrieved_at_utc": "2026-12-07T00:00:00Z",
                "version_or_terms": "fixture-v1",
                "rights_status": "UNRESOLVED",
                "storage_classification": "TEST_ONLY",
            },
        )
        enqueue(db, knowledge, "WINSMOKE-KNOWLEDGE")
        worker("market-worker", db)
        if read_task(db, knowledge["task_id"])["status"] != "queued":
            raise AssertionError("Wrong-role worker claimed the Knowledge task")

        market_criteria = [
            "market contract declares UTC",
            "volume semantics are explicit",
            "no candle coverage or price claim is made",
        ]
        market = task(
            "TASK-WINSMOKE-MARKET", "market", "MARKET_DATA_CONTRACT_REVIEW",
            "Check a market-data contract without downloading candles",
            market_criteria,
            source_references=["contract:BINANCE-SPOT-ADAUSDT-1D"],
            market_contract={
                "venue": "Binance",
                "market_type": "spot",
                "symbol": "ADAUSDT",
                "base": "ADA",
                "quote": "USDT",
                "interval": "1d",
                "timezone": "UTC",
                "volume_semantics": "base_asset",
            },
        )
        with tempfile.TemporaryDirectory(dir=DB_DIR) as tmp_child:
            child_path = Path(tmp_child) / "market-child.json"
            write_json(child_path, market)
            premature = run([
                PYTHON, str(HANDOFF), "--db", str(db),
                "--parent-task-id", knowledge["task_id"],
                "--child-task", str(child_path),
                "--idempotency-key", "WINSMOKE-PREMATURE-HANDOFF",
            ], expect_success=False)
            premature_output = premature.stdout + premature.stderr
            if not any(marker in premature_output for marker in (
                "completed parent task", "PASS review"
            )):
                raise AssertionError(
                    "Premature handoff failed for an unexpected reason: " + premature_output
                )

        knowledge_worker_output = worker("knowledge-worker", db)
        knowledge_row = read_task(db, knowledge["task_id"])
        if knowledge_row["status"] != "review_required":
            raise AssertionError(
                "Knowledge worker failed to create a reviewable artifact; "
                f"status={knowledge_row['status']}, last_error={knowledge_row.get('last_error')}, "
                f"stdout={knowledge_worker_output}"
            )
        knowledge_artifact = artifact_for(db, knowledge["task_id"])
        k_review = validation_task(
            "TASK-WINSMOKE-VALIDATE-KNOWLEDGE", knowledge["task_id"],
            knowledge_artifact, knowledge_criteria,
            ["The artifact records completeness=PASS.",
             "The artifact records rights_decision=NOT_PERFORMED."],
        )
        enqueue(db, k_review, "WINSMOKE-VALIDATE-KNOWLEDGE")
        knowledge_validation_output = worker("validation-worker", db)
        if read_task(db, k_review["task_id"])["status"] != "completed":
            raise AssertionError("Knowledge Validation worker failed: " + knowledge_validation_output)
        if read_task(db, knowledge["task_id"])["status"] != "completed":
            raise AssertionError("Knowledge parent did not complete after Validation PASS")

        with tempfile.TemporaryDirectory(dir=DB_DIR) as tmp_child:
            child_path = Path(tmp_child) / "market-child.json"
            write_json(child_path, market)
            run([PYTHON, str(HANDOFF), "--db", str(db),
                 "--parent-task-id", knowledge["task_id"],
                 "--child-task", str(child_path),
                 "--idempotency-key", "WINSMOKE-MARKET-HANDOFF"])
        market_worker_output = worker("market-worker", db)
        market_row = read_task(db, market["task_id"])
        if market_row["status"] != "review_required":
            raise AssertionError(
                "Market worker failed to create a reviewable artifact; "
                f"status={market_row['status']}, last_error={market_row.get('last_error')}, "
                f"stdout={market_worker_output}"
            )
        market_artifact = artifact_for(db, market["task_id"])
        m_review = validation_task(
            "TASK-WINSMOKE-VALIDATE-MARKET", market["task_id"],
            market_artifact, market_criteria,
            ["The artifact states timezone UTC.",
             "The artifact records base_asset volume semantics.",
             "The artifact states zero rows downloaded and no price/coverage claim."],
        )
        enqueue(db, m_review, "WINSMOKE-VALIDATE-MARKET")
        market_validation_output = worker("validation-worker", db)
        if read_task(db, m_review["task_id"])["status"] != "completed":
            raise AssertionError("Market Validation worker failed: " + market_validation_output)

        for task_id in (knowledge["task_id"], k_review["task_id"],
                        market["task_id"], m_review["task_id"]):
            if read_task(db, task_id)["status"] != "completed":
                raise AssertionError(f"Task did not complete: {task_id}")

        import sqlite3
        db_conn = sqlite3.connect(str(db))
        try:
            artifact_count = db_conn.execute("SELECT COUNT(*) FROM artifacts").fetchone()[0]
            event_count = db_conn.execute("SELECT COUNT(*) FROM task_events").fetchone()[0]
        finally:
            db_conn.close()
        if artifact_count != 4:
            raise AssertionError(f"Expected four artifacts, found {artifact_count}")
        if event_count < 12:
            raise AssertionError(f"Expected append-only audit events, found {event_count}")

    print(json.dumps({
        "result": "PASS",
        "platform": sys.platform,
        "roles_exercised": ["knowledge", "market", "validation"],
        "tasks_completed": 4,
        "artifacts_created": 4,
        "audit_events_minimum": 12,
        "wrong_role_claim_blocked": True,
        "premature_handoff_blocked": True,
        "separate_logical_worker_ids": True,
        "os_level_identity_isolation_proven": False,
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
