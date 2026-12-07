#!/usr/bin/env python3
"""Validate and enqueue one MSI task envelope into the local SQLite queue."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from jsonschema import Draft202012Validator, FormatChecker
from runtime.task_queue import connect, enqueue


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", default="runtime_state/msi.sqlite")
    parser.add_argument("--task", required=True, help="Path to a JSON task envelope")
    parser.add_argument("--idempotency-key", required=True)
    args = parser.parse_args()

    task_path = Path(args.task)
    task = json.loads(task_path.read_text(encoding="utf-8"))
    schema = json.loads((ROOT / "schemas/agent-task.schema.json").read_text(encoding="utf-8"))
    errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(task))
    if errors:
        for error in errors:
            print(f"Schema error at {list(error.absolute_path)}: {error.message}", file=sys.stderr)
        return 2

    db = connect(args.db)
    try:
        result = enqueue(db, task, args.idempotency_key, actor="local-operator")
        print(json.dumps({
            "task_id": result["task_id"],
            "status": result["status"],
            "agent_role": result["agent_role"],
            "database": str(args.db),
        }, ensure_ascii=False, sort_keys=True))
    finally:
        db.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
