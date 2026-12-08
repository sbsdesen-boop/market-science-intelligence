#!/usr/bin/env python3
"""Deterministic, read-only MSI queue runner; does not impersonate LLM agents."""
import argparse, json, sys
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
QUEUE_DIR = ROOT / "queue"
SCHEMA_PATH = REPO / "schemas" / "agent-queue.schema.json"
LOG_PATH = ROOT / "RUNNER_STATUS.md"

def load_json(path):
    with path.open("r", encoding="utf-8-sig") as handle:
        return json.load(handle)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workflow", default="WF-MR-001")
    args = parser.parse_args()
    try:
        from jsonschema import Draft202012Validator, FormatChecker
    except ImportError:
        print("ERROR: jsonschema dependency missing", file=sys.stderr)
        return 2
    queue = load_json(QUEUE_DIR / (args.workflow + ".json"))
    schema = load_json(SCHEMA_PATH)
    errors = sorted(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(queue), key=lambda e: list(e.path))
    if errors:
        for error in errors:
            print("SCHEMA ERROR at {}: {}".format(list(error.path), error.message))
        return 2
    tasks = queue["tasks"]
    by_id = {task["task_id"]: task for task in tasks}
    if len(by_id) != len(tasks):
        print("ERROR: duplicate task_id")
        return 2
    for task in tasks:
        for dep in task["depends_on"]:
            if dep not in by_id or dep == task["task_id"]:
                print("ERROR: invalid dependency {} -> {}".format(task["task_id"], dep))
                return 2
    visiting, visited = set(), set()
    def visit(task_id):
        if task_id in visiting:
            raise ValueError("dependency cycle at " + task_id)
        if task_id in visited:
            return
        visiting.add(task_id)
        for dep in by_id[task_id]["depends_on"]:
            visit(dep)
        visiting.remove(task_id)
        visited.add(task_id)
    try:
        for task_id in by_id:
            visit(task_id)
    except ValueError as exc:
        print("ERROR: " + str(exc))
        return 2
    for task in tasks:
        if task["status"] == "completed" and not (REPO / task["expected_artifact"]).is_file():
            print("ERROR: completed task artifact missing: " + task["task_id"])
            return 3
    ready = [t for t in tasks if t["status"] in ("queued", "in_progress") and
             all(by_id[d]["status"] == "completed" for d in t["depends_on"])]
    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    lines = ["# MSI Queue Runner — " + args.workflow, "",
             "- Runner timestamp UTC: " + now,
             "- Deterministic queue validation and readiness planning only.",
             "- No LLM worker invocation; no task status mutation; no auto-completion.", "",
             "| Task | Role | Status | Dependencies satisfied | Expected artifact exists |",
             "|---|---|---|---|---|"]
    for task in tasks:
        deps_ok = all(by_id[d]["status"] == "completed" for d in task["depends_on"])
        exists = (REPO / task["expected_artifact"]).is_file()
        lines.append("| {} | {} | {} | {} | {} |".format(task["task_id"], task["agent_role"],
                     task["status"], "yes" if deps_ok else "no", "yes" if exists else "no"))
    lines += ["", "## Ready queue", ""]
    lines += ["- {} — {}: {}".format(t["task_id"], t["agent_role"], t["title"]) for t in ready] or ["- No ready tasks."]
    lines += ["", "## Guardrails", "",
              "- Dependency readiness does not mean research completion.",
              "- Independent validation cannot be self-certified by the originating analyst.",
              "- No trading, external writes, bulk downloads or OKX project changes.", ""]
    LOG_PATH.write_text("\\n".join(lines), encoding="utf-8")
    print("VALIDATION_PASS workflow={} tasks={}".format(args.workflow, len(tasks)))
    print("READY_TASKS=" + (",".join(t["task_id"] for t in ready) if ready else "none"))
    print("REPORT=agents/runtime/RUNNER_STATUS.md")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
