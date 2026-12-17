"""Continuous single-host MSI worker supervisor."""
from __future__ import annotations
import argparse, json, logging, signal, time
from datetime import datetime, timezone
from logging.handlers import RotatingFileHandler
from pathlib import Path
from runtime.worker import load_worker_identity, run_once
from runtime.role_contracts import ROLE_CONTRACTS

_STOP = False
def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
def _stop(_signum, _frame):
    global _STOP
    _STOP = True
def configure_logging(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("msi.supervisor")
    logger.setLevel(logging.INFO)
    for old_handler in logger.handlers[:]:
        logger.removeHandler(old_handler)
        old_handler.close()
    handler = RotatingFileHandler(path, maxBytes=5_000_000, backupCount=5, encoding="utf-8")
    formatter = logging.Formatter("%(asctime)sZ %(levelname)s %(message)s")
    formatter.converter = time.gmtime
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    logger.addHandler(logging.StreamHandler())
    return logger
def write_status(path, status):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(status, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)
def run_service(db_path, config_path, state_dir, poll_seconds=5.0, once=False):
    if poll_seconds < 0.5:
        raise ValueError("poll_seconds must be >= 0.5")
    state = Path(state_dir)
    logger = configure_logging(state / "logs" / "supervisor.log")
    config = json.loads(Path(config_path).read_text(encoding="utf-8"))
    workers = config.get("workers", {})
    if not isinstance(workers, dict) or not workers:
        raise ValueError("operator config must contain a non-empty workers object")
    specs = []
    for worker_id in sorted(workers):
        role = load_worker_identity(config_path, worker_id)
        if role not in ROLE_CONTRACTS:
            raise PermissionError(f"worker {worker_id} has unregistered role {role}")
        specs.append((worker_id, role))
    from runtime.handlers import HANDLERS
    status = {
        "service": "MSI-LOCAL-WORKER-SUPERVISOR", "state": "starting",
        "started_at_utc": utc_now(), "last_cycle_at_utc": None,
        "last_task": None, "cycles": 0, "tasks_processed": 0,
        "workers": [{"worker_id": wid, "role": role} for wid, role in specs],
        "limitations": ["single-host local SQLite queue",
          "logical worker identities; OS-level isolation is not established",
          "deterministic allowlisted handlers only; no model or external data adapter",
          "no trading or order execution"]
    }
    status_path = state / "service-status.json"
    write_status(status_path, status)
    logger.info("service_started workers=%s db=%s", specs, db_path)
    signal.signal(signal.SIGINT, _stop)
    if hasattr(signal, "SIGTERM"):
        signal.signal(signal.SIGTERM, _stop)
    try:
        while not _STOP:
            had_work = False
            for worker_id, role in specs:
                if _STOP: break
                allowed = {k: v for k, v in HANDLERS.items() if k in ROLE_CONTRACTS[role].may_execute}
                try:
                    result = run_once(db_path, worker_id, role, handlers=allowed)
                except Exception:
                    logger.exception("worker_cycle_error worker_id=%s role=%s", worker_id, role)
                    result = {"status": "supervisor_error", "worker_id": worker_id}
                if result is not None:
                    had_work = True
                    status["tasks_processed"] += 1
                    status["last_task"] = result
                    logger.info("task_result=%s", json.dumps(result, ensure_ascii=False, sort_keys=True))
            status["cycles"] += 1
            status["last_cycle_at_utc"] = utc_now()
            status["state"] = "running"
            write_status(status_path, status)
            if once: break
            if not had_work: time.sleep(poll_seconds)
    finally:
        status["state"] = "stopped"
        status["stopped_at_utc"] = utc_now()
        write_status(status_path, status)
        logger.info("service_stopped tasks_processed=%s", status["tasks_processed"])
        for active_handler in logger.handlers[:]:
            active_handler.flush()
            logger.removeHandler(active_handler)
            active_handler.close()
    return 0
def main():
    parser = argparse.ArgumentParser(description="Run the continuous local MSI worker supervisor")
    parser.add_argument("--db", default="runtime_state/msi.sqlite")
    parser.add_argument("--config", default="config/worker-identities.local.json")
    parser.add_argument("--state-dir", default="runtime_state")
    parser.add_argument("--poll-seconds", type=float, default=5.0)
    parser.add_argument("--once", action="store_true")
    args = parser.parse_args()
    return run_service(args.db, args.config, args.state_dir, args.poll_seconds, args.once)
if __name__ == "__main__":
    raise SystemExit(main())
