#!/usr/bin/env python3
"""Validate MSI task ledger records against the canonical JSON Schema."""
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
schema = json.loads((ROOT / "schemas/agent-task.schema.json").read_text(encoding="utf-8"))
ledger = json.loads((ROOT / "agents/workflows/WF-2026-001-task-ledger.json").read_text(encoding="utf-8"))
validator = Draft202012Validator(schema, format_checker=FormatChecker())
errors = []
seen_ids = set()
for index, task in enumerate(ledger.get("tasks", [])):
    for error in validator.iter_errors(task):
        errors.append(f"tasks[{index}] {task.get('task_id')}: {error.message}")
    task_id = task.get("task_id")
    if task_id in seen_ids:
        errors.append(f"duplicate task_id: {task_id}")
    seen_ids.add(task_id)

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"VALID: {len(ledger.get('tasks', []))} task records conform to agent-task.schema.json")
