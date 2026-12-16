#!/usr/bin/env python3
"""Momentum Radar local collector scaffold.
Fail-closed: no market-data requests until the repository source-rights gate
is formally reviewed and a source-specific approval is recorded.
"""
import json, os, platform, sys, uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOG_DIR = ROOT / "logs"
RUNS_FILE = LOG_DIR / "collector_runs.jsonl"
STATUS_FILE = LOG_DIR / "latest_status.json"

def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")

def main():
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    record = {
        "schema_version": "mr-collector-run-v0.1",
        "run_id": str(uuid.uuid4()),
        "started_at_utc": utc_now(),
        "finished_at_utc": None,
        "runtime": "windows-task-scheduler",
        "host_platform": platform.platform(),
        "python_version": sys.version.split()[0],
        "status": "BLOCKED_SOURCE_RIGHTS",
        "market_data_requests": 0,
        "symbols_scanned": 0,
        "symbols_succeeded": 0,
        "symbols_failed": 0,
        "source": None,
        "errors": [],
        "note": "Heartbeat only. Recurring market-data acquisition and retention remain blocked by the repository source-rights gate."
    }
    record["finished_at_utc"] = utc_now()
    with RUNS_FILE.open("a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")
    tmp = STATUS_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, STATUS_FILE)
    print(json.dumps(record, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
