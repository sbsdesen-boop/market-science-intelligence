"""Minimal SQLite queue for MSI supervised agent tasks.

Uses only Python's standard library. The queue stores the existing MSI task
envelope as JSON and keeps runtime state/audit events in separate tables.
This is a prototype, not a deployed worker service.
"""
from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

STATUSES = {"queued", "in_progress", "blocked", "review_required", "completed", "rejected"}
TERMINAL = {"completed", "rejected"}
ALLOWED = {
    "queued": {"in_progress", "blocked", "review_required", "rejected"},
    "in_progress": {"queued", "blocked", "review_required", "completed", "rejected"},
    "blocked": {"queued", "review_required", "rejected"},
    "review_required": {"queued", "completed", "rejected", "blocked"},
    "completed": set(),
    "rejected": set(),
}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def _parse_utc(value: str) -> datetime:
    if not value.endswith("Z"):
        raise ValueError("timestamps must be UTC ISO-8601 values ending in Z")
    return datetime.fromisoformat(value[:-1] + "+00:00")


def _validate_task_schema(task: dict[str, Any]) -> None:
    schema_path = Path(__file__).resolve().parents[1] / "schemas" / "agent-task.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    errors = list(
        Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(task)
    )
    if errors:
        details = "; ".join(
            f"{list(error.absolute_path)}: {error.message}" for error in errors
        )
        raise ValueError("task envelope schema validation failed: " + details)


def connect(db_path: str | Path) -> sqlite3.Connection:
    db = sqlite3.connect(str(db_path), timeout=30, isolation_level=None)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    db.execute("PRAGMA journal_mode = WAL")
    db.executescript("""
    CREATE TABLE IF NOT EXISTS tasks (
        task_id TEXT PRIMARY KEY,
        idempotency_key TEXT NOT NULL UNIQUE,
        project_id TEXT NOT NULL,
        agent_role TEXT NOT NULL,
        payload_json TEXT NOT NULL,
        status TEXT NOT NULL CHECK(status IN
          ('queued','in_progress','blocked','review_required','completed','rejected')),
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL,
        lease_owner TEXT,
        lease_expires_at TEXT,
        attempt_count INTEGER NOT NULL DEFAULT 0 CHECK(attempt_count >= 0),
        max_attempts INTEGER NOT NULL DEFAULT 2 CHECK(max_attempts >= 1),
        last_error TEXT
    );
    CREATE TABLE IF NOT EXISTS artifacts (
        artifact_id TEXT PRIMARY KEY,
        task_id TEXT NOT NULL REFERENCES tasks(task_id),
        created_at TEXT NOT NULL,
        content TEXT NOT NULL,
        content_sha256 TEXT NOT NULL,
        provenance_json TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS task_events (
        event_id INTEGER PRIMARY KEY AUTOINCREMENT,
        task_id TEXT NOT NULL REFERENCES tasks(task_id),
        event_at TEXT NOT NULL,
        actor TEXT NOT NULL,
        from_status TEXT,
        to_status TEXT NOT NULL,
        detail TEXT NOT NULL DEFAULT '{}'
    );
    CREATE INDEX IF NOT EXISTS idx_tasks_queue ON tasks(status, created_at);
    CREATE INDEX IF NOT EXISTS idx_events_task ON task_events(task_id, event_id);
    CREATE TRIGGER IF NOT EXISTS task_events_no_update
      BEFORE UPDATE ON task_events BEGIN SELECT RAISE(ABORT, 'task_events are append-only'); END;
    CREATE TRIGGER IF NOT EXISTS task_events_no_delete
      BEFORE DELETE ON task_events BEGIN SELECT RAISE(ABORT, 'task_events are append-only'); END;
    """)
    return db


def enqueue(db: sqlite3.Connection, task: dict[str, Any], idempotency_key: str,
            max_attempts: int = 2, actor: str = "orchestrator") -> dict[str, Any]:
    required = ("task_id", "project_id", "agent_role", "question", "scope",
                "expected_artifact", "acceptance_criteria", "as_of_utc", "status",
                "approval_gates")
    missing = [key for key in required if key not in task]
    if missing:
        raise ValueError(f"task envelope missing required fields: {', '.join(missing)}")
    from runtime.role_contracts import ROLE_CONTRACTS
    if task["agent_role"] not in ROLE_CONTRACTS:
        raise PermissionError("task role is not enabled in this runtime: " + str(task["agent_role"]))
    _validate_task_schema(task)
    task_type = task.get("task_type")
    if task_type and task_type not in ROLE_CONTRACTS[task["agent_role"]].may_execute:
        raise PermissionError(
            f"{task['agent_role']} may not execute {task_type}"
        )
    if task["status"] != "queued":
        raise ValueError("new tasks must enter the queue with status='queued'")
    if not idempotency_key.strip():
        raise ValueError("idempotency_key must be non-empty")
    if max_attempts < 1:
        raise ValueError("max_attempts must be >= 1")
    _parse_utc(task["as_of_utc"])
    now = utc_now()
    payload = dict(task)
    payload["status"] = "queued"
    db.execute("BEGIN IMMEDIATE")
    try:
        db.execute("""INSERT INTO tasks
          (task_id,idempotency_key,project_id,agent_role,payload_json,status,
           created_at,updated_at,max_attempts)
          VALUES (?,?,?,?,?,'queued',?,?,?)""",
          (task["task_id"], idempotency_key, task["project_id"], task["agent_role"],
           json.dumps(payload, sort_keys=True), now, now, max_attempts))
        db.execute("""INSERT INTO task_events
          (task_id,event_at,actor,from_status,to_status,detail)
          VALUES (?,?,?,NULL,'queued',?)""",
          (task["task_id"], now, actor, json.dumps({"event":"enqueued"})))
        db.execute("COMMIT")
    except Exception:
        db.execute("ROLLBACK")
        raise
    return get_task(db, task["task_id"])


def get_task(db: sqlite3.Connection, task_id: str) -> dict[str, Any] | None:
    row = db.execute("SELECT * FROM tasks WHERE task_id=?", (task_id,)).fetchone()
    return dict(row) if row else None


def _dependencies_ready(db: sqlite3.Connection, payload_json: str) -> bool:
    payload = json.loads(payload_json)
    # Parentage is lineage only. Execution dependencies are explicit edges.
    # "depends_on" remains a read-only legacy alias for older task records.
    deps = list(payload.get("depends_on_task_ids", payload.get("depends_on", [])))
    if not deps:
        return True
    for dep in deps:
        row = db.execute("SELECT status FROM tasks WHERE task_id=?", (dep,)).fetchone()
        if row is None or row["status"] != "completed":
            return False
    return True


def claim_next(db: sqlite3.Connection, worker_id: str, worker_role: str, lease_seconds: int = 300) -> dict[str, Any] | None:
    """Claim only tasks assigned to this registered role."""
    if not worker_id.strip() or not worker_role.strip():
        raise ValueError("worker_id and worker_role are required")
    from runtime.role_contracts import ROLE_CONTRACTS
    if worker_role not in ROLE_CONTRACTS:
        raise PermissionError(f"unregistered worker role: {worker_role}")
    if lease_seconds < 1:
        raise ValueError("lease_seconds must be >= 1")
    now_dt = datetime.now(timezone.utc)
    now = now_dt.isoformat(timespec="seconds").replace("+00:00", "Z")
    expiry = (now_dt + timedelta(seconds=lease_seconds)).isoformat(timespec="seconds").replace("+00:00", "Z")
    db.execute("BEGIN IMMEDIATE")
    try:
        rows = db.execute("""SELECT * FROM tasks WHERE status='queued' AND agent_role=?
          AND attempt_count < max_attempts ORDER BY created_at, task_id""", (worker_role,)).fetchall()
        chosen = next((row for row in rows if _dependencies_ready(db, row["payload_json"])), None)
        if chosen is None:
            db.execute("COMMIT")
            return None
        old = chosen["status"]
        payload = json.loads(chosen["payload_json"])
        payload["status"] = "in_progress"
        db.execute("""UPDATE tasks SET status='in_progress',payload_json=?,updated_at=?,
          lease_owner=?,lease_expires_at=?,attempt_count=attempt_count+1
          WHERE task_id=?""", (json.dumps(payload, sort_keys=True), now, worker_id, expiry, chosen["task_id"]))
        db.execute("""INSERT INTO task_events
          (task_id,event_at,actor,from_status,to_status,detail)
          VALUES (?,?,?,?,?,?)""",
          (chosen["task_id"], now, worker_id, old, "in_progress",
           json.dumps({"event":"claimed","lease_expires_at":expiry})))
        db.execute("COMMIT")
    except Exception:
        db.execute("ROLLBACK")
        raise
    return get_task(db, chosen["task_id"])


def transition(db: sqlite3.Connection, task_id: str, new_status: str, actor: str,
               detail: dict[str, Any] | None = None, error: str | None = None) -> dict[str, Any]:
    if new_status not in STATUSES:
        raise ValueError(f"unsupported status: {new_status}")
    db.execute("BEGIN IMMEDIATE")
    try:
        row = db.execute("SELECT * FROM tasks WHERE task_id=?", (task_id,)).fetchone()
        if row is None:
            raise KeyError(task_id)
        old = row["status"]
        if new_status == "completed":
            raise ValueError("completed requires artifact submission and independent validation")
        if new_status not in ALLOWED[old]:
            raise ValueError(f"invalid transition: {old} -> {new_status}")
        now = utc_now()
        payload = json.loads(row["payload_json"])
        payload["status"] = new_status
        db.execute("""UPDATE tasks SET status=?,payload_json=?,updated_at=?,lease_owner=NULL,
          lease_expires_at=NULL,last_error=? WHERE task_id=?""",
          (new_status, json.dumps(payload, sort_keys=True), now, error, task_id))
        db.execute("""INSERT INTO task_events
          (task_id,event_at,actor,from_status,to_status,detail)
          VALUES (?,?,?,?,?,?)""",
          (task_id, now, actor, old, new_status, json.dumps(detail or {}, sort_keys=True)))
        db.execute("COMMIT")
    except Exception:
        db.execute("ROLLBACK")
        raise
    return get_task(db, task_id)


def recover_expired_leases(db: sqlite3.Connection) -> int:
    now_dt = datetime.now(timezone.utc)
    now = now_dt.isoformat(timespec="seconds").replace("+00:00", "Z")
    rows = db.execute("""SELECT task_id,attempt_count,max_attempts FROM tasks
      WHERE status='in_progress' AND lease_expires_at IS NOT NULL
      AND lease_expires_at <= ?""", (now,)).fetchall()
    recovered = 0
    for row in rows:
        target = "queued" if row["attempt_count"] < row["max_attempts"] else "blocked"
        transition(db, row["task_id"], target, "lease-reaper",
                   {"event":"lease_expired","attempt_count":row["attempt_count"]},
                   error="worker lease expired")
        recovered += 1
    return recovered


def list_events(db: sqlite3.Connection, task_id: str) -> list[dict[str, Any]]:
    return [dict(row) for row in db.execute(
        "SELECT * FROM task_events WHERE task_id=? ORDER BY event_id", (task_id,))]



def complete_with_artifact(db: sqlite3.Connection, task_id: str, artifact_id: str,
                           content: str, provenance: list[str], actor: str) -> dict[str, Any]:
    """Persist immutable output+provenance before allowing completed status."""
    import hashlib
    if not content.strip():
        raise ValueError("artifact content must be non-empty")
    if not provenance:
        raise ValueError("at least one provenance reference is required")
    row = db.execute("SELECT status FROM tasks WHERE task_id=?", (task_id,)).fetchone()
    if row is None:
        raise KeyError(task_id)
    if row["status"] != "in_progress":
        raise ValueError("only an in_progress task can be completed")
    digest = hashlib.sha256(content.encode("utf-8")).hexdigest()
    now = utc_now()
    db.execute("BEGIN IMMEDIATE")
    try:
        db.execute("""INSERT INTO artifacts
          (artifact_id,task_id,created_at,content,content_sha256,provenance_json)
          VALUES (?,?,?,?,?,?)""",
          (artifact_id, task_id, now, content, digest, json.dumps(provenance, sort_keys=True)))
        task_row = db.execute("SELECT payload_json FROM tasks WHERE task_id=?", (task_id,)).fetchone()
        payload = json.loads(task_row["payload_json"])
        payload.setdefault("output_artifact_ids", []).append(artifact_id)
        payload["producer_id"] = actor
        payload["status"] = "review_required"
        db.execute("""UPDATE tasks SET status='review_required',payload_json=?,updated_at=?,
          lease_owner=NULL,lease_expires_at=NULL,last_error=NULL WHERE task_id=?""",
          (json.dumps(payload, sort_keys=True), now, task_id))
        db.execute("""INSERT INTO task_events
          (task_id,event_at,actor,from_status,to_status,detail)
          VALUES (?,?,?,'in_progress','review_required',?)""",
          (task_id, now, actor, json.dumps({"artifact_id":artifact_id,"sha256":digest,
                                           "provenance":provenance}, sort_keys=True)))
        db.execute("COMMIT")
    except Exception:
        db.execute("ROLLBACK")
        raise
    return get_task(db, task_id)


def get_artifact(db: sqlite3.Connection, artifact_id: str) -> dict[str, Any] | None:
    row = db.execute("SELECT * FROM artifacts WHERE artifact_id=?", (artifact_id,)).fetchone()
    return dict(row) if row else None


def accept_review(db: sqlite3.Connection, task_id: str, artifact_id: str,
                  reviewer_id: str, reviewer_role: str, decision: str,
                  evidence: str) -> dict[str, Any]:
    """Independent validation gate for artifacts awaiting review."""
    if reviewer_role != "validation":
        raise PermissionError("only validation role may accept a research artifact")
    if decision not in {"PASS", "FAIL", "NOT_TESTED"}:
        raise ValueError("decision must be PASS, FAIL, or NOT_TESTED")
    if not reviewer_id.strip() or not evidence.strip():
        raise ValueError("reviewer identity and evidence are required")
    db.execute("BEGIN IMMEDIATE")
    try:
        row = db.execute("SELECT * FROM tasks WHERE task_id=?", (task_id,)).fetchone()
        if row is None:
            raise KeyError(task_id)
        if row["status"] != "review_required":
            raise ValueError("task is not awaiting review")
        artifact = db.execute("SELECT * FROM artifacts WHERE artifact_id=? AND task_id=?",
                              (artifact_id, task_id)).fetchone()
        if artifact is None:
            raise ValueError("review artifact does not belong to this task")
        payload = json.loads(row["payload_json"])
        producer = payload.get("producer_id")
        if producer and producer == reviewer_id:
            raise PermissionError("producer cannot independently review its own artifact")
        target = "completed" if decision == "PASS" else ("blocked" if decision == "NOT_TESTED" else "rejected")
        now = utc_now()
        payload["status"] = target
        payload.setdefault("review", []).append({
            "artifact_id": artifact_id, "reviewer_id": reviewer_id,
            "reviewer_role": reviewer_role, "decision": decision,
            "evidence": evidence, "reviewed_at_utc": now})
        db.execute("UPDATE tasks SET status=?,payload_json=?,updated_at=?,last_error=NULL WHERE task_id=?",
                   (target, json.dumps(payload, sort_keys=True), now, task_id))
        db.execute("INSERT INTO task_events (task_id,event_at,actor,from_status,to_status,detail) VALUES (?,?,?,?,?,?)",
                   (task_id, now, reviewer_id, "review_required", target,
                    json.dumps({"event":"independent_review","artifact_id":artifact_id,
                                "decision":decision,"evidence":evidence}, sort_keys=True)))
        db.execute("COMMIT")
    except Exception:
        db.execute("ROLLBACK")
        raise
    return get_task(db, task_id)


def complete_validation_review(db: sqlite3.Connection, review_task_id: str,
                               target_task_id: str, target_artifact_id: str,
                               reviewer_id: str, review_artifact_id: str,
                               content: str, provenance: list[str], decision: str,
                               evidence: str) -> dict[str, Any]:
    """Atomically record a Validation task artifact and its decision on a target artifact."""
    import hashlib
    from runtime.role_contracts import require_independent_reviewer

    if decision not in {"PASS", "FAIL", "NOT_TESTED"}:
        raise ValueError("decision must be PASS, FAIL, or NOT_TESTED")
    if not reviewer_id.strip() or not content.strip() or not provenance or not evidence.strip():
        raise ValueError("reviewer, content, provenance, and evidence are required")
    digest = hashlib.sha256(content.encode("utf-8")).hexdigest()
    now = utc_now()
    db.execute("BEGIN IMMEDIATE")
    try:
        review_row = db.execute("SELECT * FROM tasks WHERE task_id=?", (review_task_id,)).fetchone()
        target_row = db.execute("SELECT * FROM tasks WHERE task_id=?", (target_task_id,)).fetchone()
        artifact = db.execute("SELECT * FROM artifacts WHERE artifact_id=? AND task_id=?",
                              (target_artifact_id, target_task_id)).fetchone()
        if review_row is None or target_row is None:
            raise KeyError(review_task_id if review_row is None else target_task_id)
        if review_row["status"] != "in_progress" or review_row["agent_role"] != "validation":
            raise ValueError("review task must be in_progress and assigned to validation")
        if target_row["status"] != "review_required" or artifact is None:
            raise ValueError("target task/artifact is not awaiting review")
        review_payload = json.loads(review_row["payload_json"])
        target_payload = json.loads(target_row["payload_json"])
        require_independent_reviewer(
            target_payload.get("agent_role", ""), "validation",
            target_payload.get("producer_id", ""), reviewer_id
        )
        target_status = "completed" if decision == "PASS" else (
            "rejected" if decision == "FAIL" else "blocked"
        )
        db.execute("""INSERT INTO artifacts
          (artifact_id,task_id,created_at,content,content_sha256,provenance_json)
          VALUES (?,?,?,?,?,?)""",
          (review_artifact_id, review_task_id, now, content, digest,
           json.dumps(provenance, sort_keys=True)))
        target_payload["status"] = target_status
        target_payload.setdefault("review", []).append({
            "artifact_id": target_artifact_id,
            "review_artifact_id": review_artifact_id,
            "reviewer_id": reviewer_id,
            "reviewer_role": "validation",
            "decision": decision,
            "evidence": evidence,
            "reviewed_at_utc": now,
        })
        review_payload["status"] = "completed"
        review_payload.setdefault("output_artifact_ids", []).append(review_artifact_id)
        review_payload["review_decision"] = decision
        review_payload["reviewed_target_task_id"] = target_task_id
        db.execute("""UPDATE tasks SET status=?,payload_json=?,updated_at=?,last_error=NULL
          WHERE task_id=?""",
          (target_status, json.dumps(target_payload, sort_keys=True), now, target_task_id))
        db.execute("""UPDATE tasks SET status='completed',payload_json=?,updated_at=?,
          lease_owner=NULL,lease_expires_at=NULL,last_error=NULL WHERE task_id=?""",
          (json.dumps(review_payload, sort_keys=True), now, review_task_id))
        db.execute("""INSERT INTO task_events
          (task_id,event_at,actor,from_status,to_status,detail)
          VALUES (?,?,?,?,?,?)""",
          (target_task_id, now, reviewer_id, "review_required", target_status,
           json.dumps({"event":"independent_review","artifact_id":target_artifact_id,
                       "review_artifact_id":review_artifact_id,"decision":decision,
                       "evidence":evidence}, sort_keys=True)))
        db.execute("""INSERT INTO task_events
          (task_id,event_at,actor,from_status,to_status,detail)
          VALUES (?,?,?,'in_progress','completed',?)""",
          (review_task_id, now, reviewer_id,
           json.dumps({"event":"validation_task_completed","target_task_id":target_task_id,
                       "review_artifact_id":review_artifact_id,"decision":decision}, sort_keys=True)))
        db.execute("COMMIT")
    except Exception:
        db.execute("ROLLBACK")
        raise
    return get_task(db, review_task_id)


def enqueue_handoff(db: sqlite3.Connection, parent_task_id: str,
                    child_task: dict[str, Any], idempotency_key: str,
                    actor: str = "orchestrator") -> dict[str, Any]:
    """Create a role-to-role child task only after a reviewed PASS parent artifact."""
    parent = get_task(db, parent_task_id)
    if parent is None:
        raise KeyError(parent_task_id)
    if parent["status"] != "completed":
        raise ValueError("handoff requires a completed parent task")
    parent_payload = json.loads(parent["payload_json"])
    reviews = parent_payload.get("review", [])
    if not reviews or reviews[-1].get("decision") != "PASS":
        raise ValueError("handoff requires a latest independent PASS review")
    if not parent_payload.get("output_artifact_ids"):
        raise ValueError("handoff requires a parent output artifact")
    child = dict(child_task)
    if child.get("agent_role") == parent["agent_role"]:
        raise ValueError("handoff must route to a different logical role")
    if child.get("agent_role") not in {"knowledge", "market", "validation"}:
        raise PermissionError("handoff target role is not enabled in this runtime")
    existing_parent = child.get("parent_task_id")
    if existing_parent not in (None, parent_task_id):
        raise ValueError("child task already has a different parent_task_id")
    child["parent_task_id"] = parent_task_id
    dependencies = list(child.get("depends_on_task_ids", []))
    if parent_task_id not in dependencies:
        dependencies.append(parent_task_id)
    child["depends_on_task_ids"] = dependencies
    child["status"] = "queued"
    return enqueue(db, child, idempotency_key, actor=actor)
