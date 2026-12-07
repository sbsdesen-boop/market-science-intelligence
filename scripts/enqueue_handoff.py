#!/usr/bin/env python3
"""Create a child task after a parent's independent PASS review."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from jsonschema import Draft202012Validator, FormatChecker
from runtime.task_queue import connect, enqueue_handoff


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", default="runtime_state/msi.sqlite")
    parser.add_argument("--parent-task-id", required=True)
    parser.add_argument("--child-task", required=True)
    parser.add_argument("--idempotency-key", required=True)
    args = parser.parse_args()

    child = json.loads(Path(args.child_task).read_text(encoding="utf-8"))
    child["parent_task_id"] = args.parent_task_id
    dependencies = list(child.get("depends_on_task_ids", []))
    if args.parent_task_id not in dependencies:
        dependencies.append(args.parent_task_id)
    child["depends_on_task_ids"] = dependencies
    schema = json.loads((ROOT / "schemas/agent-task.schema.json").read_text(encoding="utf-8"))
    errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(child))
    if errors:
        for error in errors:
            print(f"Schema error at {list(error.absolute_path)}: {error.message}", file=sys.stderr)
        return 2

    db = connect(args.db)
    try:
        result = enqueue_handoff(
            db, args.parent_task_id, child, args.idempotency_key, actor="local-operator"
        )
        print(json.dumps({
            "task_id": result["task_id"],
            "parent_task_id": args.parent_task_id,
            "agent_role": result["agent_role"],
            "status": result["status"],
        }, ensure_ascii=False, sort_keys=True))
    finally:
        db.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
