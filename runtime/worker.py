"""Supervised single-task worker engine.

Only explicitly reviewed deterministic handlers are executable. No model calls,
network access, arbitrary task code, or trading capability are provided here.
"""
from __future__ import annotations

import argparse
import json
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from runtime.role_contracts import require_role
from runtime.task_queue import connect, claim_next, complete_with_artifact, transition
from runtime.validation import run_independent_review


@dataclass(frozen=True)
class WorkerOutput:
    content: str
    provenance: tuple[str, ...]


Handler = Callable[[dict], WorkerOutput]


def run_once(db_path: str, worker_id: str, worker_role: str,
             handlers: dict[str, Handler], lease_seconds: int = 300) -> dict | None:
    """Claim one role-matched task, execute its allowlisted handler and request review."""
    db = connect(db_path)
    try:
        task_row = claim_next(db, worker_id, worker_role, lease_seconds)
        if task_row is None:
            return None
        payload = json.loads(task_row["payload_json"])
        task_type = payload.get("task_type")
        if not task_type:
            transition(db, task_row["task_id"], "blocked", worker_id,
                       {"reason": "task_type_missing"})
            return {"task_id": task_row["task_id"], "status": "blocked",
                    "reason": "task_type_missing"}
        try:
            require_role(worker_role, task_type)
            if task_type == "INDEPENDENT_REVIEW":
                if worker_role != "validation":
                    raise PermissionError("INDEPENDENT_REVIEW is restricted to validation")
                return run_independent_review(db, task_row, payload, worker_id)
            handler = handlers.get(task_type)
            if handler is None:
                raise LookupError(f"no reviewed handler registered for {task_type}")
            output = handler(payload)
            if not isinstance(output, WorkerOutput):
                raise TypeError("handler must return WorkerOutput")
            if not output.content.strip() or not output.provenance:
                raise ValueError("handler output requires content and provenance")
            artifact_id = "ART-" + uuid.uuid4().hex
            result = complete_with_artifact(
                db, task_row["task_id"], artifact_id, output.content,
                list(output.provenance), worker_id)
            return {"task_id": task_row["task_id"], "artifact_id": artifact_id,
                    "status": result["status"]}
        except Exception as exc:
            transition(db, task_row["task_id"], "blocked", worker_id,
                       {"reason": "worker_execution_failed", "error_type": type(exc).__name__},
                       error=str(exc))
            return {"task_id": task_row["task_id"], "status": "blocked",
                    "error_type": type(exc).__name__}
    finally:
        db.close()


def load_worker_identity(config_path: str, worker_id: str) -> str:
    """Read role assignment from an operator-controlled config outside the repo."""
    config = json.loads(Path(config_path).read_text(encoding="utf-8"))
    role = config.get("workers", {}).get(worker_id)
    if not role:
        raise PermissionError("worker identity is not registered in local operator config")
    return role


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", required=True)
    parser.add_argument("--worker-id", required=True)
    parser.add_argument("--config", required=True)
    args = parser.parse_args()
    role = load_worker_identity(args.config, args.worker_id)
    # Import after WorkerOutput is defined; the handler module imports this type.
    from runtime.handlers import HANDLERS
    from runtime.role_contracts import ROLE_CONTRACTS
    allowed = {
        task_type: handler for task_type, handler in HANDLERS.items()
        if task_type in ROLE_CONTRACTS[role].may_execute
    }
    result = run_once(args.db, args.worker_id, role, handlers=allowed)
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
