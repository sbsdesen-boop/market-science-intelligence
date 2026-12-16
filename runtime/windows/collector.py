#!/usr/bin/env python3
"""Momentum Radar live Kraken Spot observer.

Fetches one public all-pairs Ticker snapshot. No API key, orders, private
endpoints, bulk historical downloads, or OKX integration.
"""
import json
import os
import platform
import sys
import time
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOG_DIR = ROOT / "logs"
RUNS_FILE = LOG_DIR / "collector_runs.jsonl"
STATUS_FILE = LOG_DIR / "latest_status.json"
API_URL = "https://api.kraken.com/0/public/Ticker"
TIMEOUT_SECONDS = 20
RETENTION_DAYS = 30
CANDIDATE_MOVE_PCT = float(os.getenv("MR_CANDIDATE_MOVE_PCT", "1.0"))
MAX_CANDIDATES = 40
USER_AGENT = "MomentumRadar-PrivateResearch/1.0"


def utc_now():
    return datetime.now(timezone.utc)


def iso(dt):
    return dt.isoformat(timespec="seconds").replace("+00:00", "Z")


def request_ticker():
    req = urllib.request.Request(API_URL, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as response:
        if response.status != 200:
            raise RuntimeError("Kraken HTTP status {}".format(response.status))
        payload = json.loads(response.read().decode("utf-8"))
    if payload.get("error"):
        raise RuntimeError("Kraken API error: " + "; ".join(payload["error"]))
    result = payload.get("result")
    if not isinstance(result, dict) or not result:
        raise RuntimeError("Kraken returned an empty or invalid ticker result")
    return result


def number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def build_rows(tickers, observed_at):
    rows = []
    for pair, item in tickers.items():
        if not isinstance(item, dict):
            continue
        last = number((item.get("c") or [None])[0])
        today_open = number(item.get("o"))
        volume_24h = number((item.get("v") or [None, None])[1])
        vwap_24h = number((item.get("p") or [None, None])[1])
        bid = number((item.get("b") or [None])[0])
        ask = number((item.get("a") or [None])[0])
        high_24h = number((item.get("h") or [None, None])[1])
        low_24h = number((item.get("l") or [None, None])[1])
        trades_24h = (item.get("t") or [None, None])[1]
        daily_change = None
        if last is not None and today_open not in (None, 0):
            daily_change = (last / today_open - 1.0) * 100.0
        spread_pct = None
        if bid is not None and ask is not None and (bid + ask) > 0:
            spread_pct = (ask - bid) / ((ask + bid) / 2.0) * 100.0
        rows.append({
            "pair": pair,
            "last": last,
            "utc_day_open": today_open,
            "change_since_utc_day_open_pct": round(daily_change, 6) if daily_change is not None else None,
            "volume_base_last_24h": volume_24h,
            "vwap_last_24h": vwap_24h,
            "high_last_24h": high_24h,
            "low_last_24h": low_24h,
            "trades_last_24h": trades_24h,
            "bid": bid,
            "ask": ask,
            "spread_pct": round(spread_pct, 6) if spread_pct is not None else None,
            "observed_at_utc": iso(observed_at),
        })
    return rows


def prune_old_records():
    if not RUNS_FILE.exists():
        return
    cutoff = utc_now() - timedelta(days=RETENTION_DAYS)
    kept = []
    with RUNS_FILE.open("r", encoding="utf-8") as handle:
        for line in handle:
            try:
                record = json.loads(line)
                stamp = datetime.fromisoformat(record["started_at_utc"].replace("Z", "+00:00"))
                if stamp >= cutoff:
                    kept.append(line.rstrip("\\n"))
            except (ValueError, KeyError, TypeError):
                # Preserve malformed lines for later inspection; never silently erase them.
                kept.append(line.rstrip("\\n"))
    tmp = RUNS_FILE.with_suffix(".tmp")
    tmp.write_text("".join(line + "\\n" for line in kept), encoding="utf-8")
    os.replace(tmp, RUNS_FILE)


def main():
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    started = utc_now()
    run_id = str(uuid.uuid4())
    record = {
        "schema_version": "mr-kraken-live-observation-v1.0",
        "run_id": run_id,
        "started_at_utc": iso(started),
        "finished_at_utc": None,
        "runtime": "windows-task-scheduler",
        "host_platform": platform.platform(),
        "python_version": sys.version.split()[0],
        "source": "Kraken Spot public REST API /0/public/Ticker",
        "request_count": 0,
        "symbols_scanned": 0,
        "symbols_succeeded": 0,
        "status": "STARTED",
        "measurement_notes": [
            "Ticker v[1] and p[1] represent rolling last-24h base volume and VWAP as returned by Kraken.",
            "Change is calculated from Kraken Ticker field o (UTC-day open), NOT rolling-24h return and NOT the research daily close-to-close label.",
            "This is a point-in-time observation, not a complete market scan across all exchanges or historical universe."
        ],
        "candidates": [],
        "errors": []
    }
    try:
        tickers = request_ticker()
        record["request_count"] = 1
        observed = utc_now()
        rows = build_rows(tickers, observed)
        record["symbols_scanned"] = len(rows)
        record["symbols_succeeded"] = len(rows)
        candidates = [
            row for row in rows
            if row["change_since_utc_day_open_pct"] is not None
            and abs(row["change_since_utc_day_open_pct"]) >= CANDIDATE_MOVE_PCT
        ]
        candidates.sort(key=lambda row: abs(row["change_since_utc_day_open_pct"]), reverse=True)
        record["candidates"] = candidates[:MAX_CANDIDATES]
        record["status"] = "SUCCESS"
        record["candidate_rule"] = "absolute change from Kraken UTC-day open >= {:.4f}%".format(CANDIDATE_MOVE_PCT)
        record["candidate_count_before_cap"] = len(candidates)
        record["finished_at_utc"] = iso(utc_now())
        record["elapsed_seconds"] = round((utc_now() - started).total_seconds(), 3)
    except (urllib.error.URLError, TimeoutError, OSError, ValueError, RuntimeError) as exc:
        record["status"] = "FAILED"
        record["errors"].append("{}: {}".format(type(exc).__name__, str(exc)))
        record["finished_at_utc"] = iso(utc_now())
        record["elapsed_seconds"] = round((utc_now() - started).total_seconds(), 3)

    with RUNS_FILE.open("a", encoding="utf-8", newline="\\n") as handle:
        handle.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\\n")
    tmp = STATUS_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
    os.replace(tmp, STATUS_FILE)
    prune_old_records()
    print(json.dumps(record, ensure_ascii=False, indent=2))
    return 0 if record["status"] == "SUCCESS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
