#!/usr/bin/env python3
"""Compare local Kraken OHLCVT archive CSVs with Binance Vision kline CSV/ZIP files.

This tool reads only user-supplied local files. It does not download, upload, or publish
market data. Kraken CSV schema: timestamp,open,high,low,close,volume,trades (no header).
Binance Vision kline schema: standard 12-column Spot kline CSV (no header).
All timestamps are normalized to UTC. Volume remains venue-reported base-asset volume;
it is never treated as directly interchangeable market-wide volume.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

START = datetime(2025, 3, 1, tzinfo=timezone.utc)
END = datetime(2025, 3, 4, tzinfo=timezone.utc)  # exclusive
ASSETS = {"ADA": "ADA/USD", "SOL": "SOL/USD", "XRP": "XRP/USD"}


def utc_iso(ms: int) -> str:
    return datetime.fromtimestamp(ms / 1000, tz=timezone.utc).isoformat().replace("+00:00", "Z")


def parse_assignment(value: str) -> tuple[str, str, Path]:
    # SYMBOL:INTERVAL=PATH; split once so Windows drive letters remain intact.
    if "=" not in value or ":" not in value.split("=", 1)[0]:
        raise argparse.ArgumentTypeError("Expected SYMBOL:INTERVAL=PATH")
    key, raw_path = value.split("=", 1)
    symbol, interval = key.split(":", 1)
    symbol, interval = symbol.upper(), interval.lower()
    if symbol not in ASSETS or interval not in {"1d", "1h", "15m"}:
        raise argparse.ArgumentTypeError("Symbol must be ADA/SOL/XRP and interval 1d/1h/15m")
    return symbol, interval, Path(raw_path.strip('"'))


def csv_rows(path: Path) -> Iterable[list[str]]:
    if not path.is_file():
        raise FileNotFoundError(path)
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as zf:
            members = [n for n in zf.namelist() if n.lower().endswith(".csv")]
            if len(members) != 1:
                raise ValueError(f"{path}: expected exactly one CSV in ZIP, found {len(members)}")
            with zf.open(members[0]) as raw:
                import io
                wrapper = io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")
                yield from csv.reader(wrapper)
    else:
        with path.open("r", encoding="utf-8-sig", newline="") as f:
            yield from csv.reader(f)


def validate_candle(path: Path, line_no: int, row: dict) -> None:
    values = [row[k] for k in ("open", "high", "low", "close", "base_volume")]
    if not all(math.isfinite(v) for v in values):
        raise ValueError(f"{path}:{line_no}: non-finite OHLCV value")
    if min(values[:4]) <= 0 or row["base_volume"] < 0:
        raise ValueError(f"{path}:{line_no}: non-positive price or negative volume")
    if row["high"] < max(row["open"], row["close"], row["low"]):
        raise ValueError(f"{path}:{line_no}: high violates OHLC invariant")
    if row["low"] > min(row["open"], row["close"], row["high"]):
        raise ValueError(f"{path}:{line_no}: low violates OHLC invariant")


def insert_unique(out: dict[int, dict], ts: int, row: dict, path: Path, line_no: int) -> None:
    if ts in out:
        raise ValueError(f"{path}:{line_no}: duplicate candle timestamp {utc_iso(ts)}")
    validate_candle(path, line_no, row)
    out[ts] = row


def load_kraken(path: Path) -> dict[int, dict]:
    out = {}
    for line_no, row in enumerate(csv_rows(path), 1):
        if not row or all(not x.strip() for x in row):
            continue
        if len(row) < 7:
            raise ValueError(f"{path}:{line_no}: expected 7 Kraken columns, got {len(row)}")
        ts = int(float(row[0]) * 1000)
        item = {
            "open": float(row[1]), "high": float(row[2]), "low": float(row[3]),
            "close": float(row[4]), "base_volume": float(row[5]),
            "trades": int(float(row[6])),
        }
        insert_unique(out, ts, item, path, line_no)
    return out


def load_binance(path: Path) -> dict[int, dict]:
    out = {}
    for line_no, row in enumerate(csv_rows(path), 1):
        if not row or all(not x.strip() for x in row):
            continue
        if len(row) < 11:
            raise ValueError(f"{path}:{line_no}: expected >=11 Binance kline columns, got {len(row)}")
        # Vision Spot timestamps are milliseconds since Unix epoch.
        ts = int(row[0])
        item = {
            "open": float(row[1]), "high": float(row[2]), "low": float(row[3]),
            "close": float(row[4]), "base_volume": float(row[5]),
            "quote_volume": float(row[7]), "trades": int(float(row[8])),
        }
        insert_unique(out, ts, item, path, line_no)
    return out


def in_window(ts: int) -> bool:
    dt = datetime.fromtimestamp(ts / 1000, tz=timezone.utc)
    return START <= dt < END


def close_returns(data: dict[int, dict]) -> dict[int, float]:
    result = {}
    previous = None
    for ts in sorted(data):
        close = data[ts]["close"]
        if previous is not None and previous > 0:
            result[ts] = (close / previous - 1.0) * 100.0
        previous = close
    return result


def compare_pair(symbol: str, interval: str, k: dict[int, dict], b: dict[int, dict]) -> list[dict]:
    kr, br = close_returns(k), close_returns(b)
    rows = []
    for ts in sorted(set(k) & set(b)):
        if not in_window(ts):
            continue
        a, z = k[ts], b[ts]
        item = {
            "symbol": symbol, "kraken_pair": ASSETS[symbol], "binance_symbol": symbol + "USDT",
            "interval": interval, "open_time_utc": utc_iso(ts),
            "kraken_open": a["open"], "binance_open": z["open"],
            "kraken_high": a["high"], "binance_high": z["high"],
            "kraken_low": a["low"], "binance_low": z["low"],
            "kraken_close": a["close"], "binance_close": z["close"],
            "close_ratio_kraken_over_binance": a["close"] / z["close"] if z["close"] else None,
            "kraken_base_volume": a["base_volume"], "binance_base_volume": z["base_volume"],
            "kraken_trades": a["trades"], "binance_trades": z["trades"],
            "kraken_close_return_pct": kr.get(ts), "binance_close_return_pct": br.get(ts),
            "return_abs_diff_percentage_points": (
                abs(kr[ts] - br[ts]) if ts in kr and ts in br else None
            ),
            "volume_note": "Venue-reported base volume; compare as venue-specific activity, not additive/equivalent volume",
        }
        if interval == "1d":
            item["binance_quote_volume_usdt"] = z.get("quote_volume")
        rows.append(item)
    return rows


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--kraken", action="append", type=parse_assignment, default=[],
                    metavar="SYMBOL:INTERVAL=PATH", help="Local extracted Kraken CSV; repeat per file")
    ap.add_argument("--binance", action="append", type=parse_assignment, default=[],
                    metavar="SYMBOL:INTERVAL=PATH", help="Local Binance Vision CSV or one-CSV ZIP; repeat per file")
    ap.add_argument("--out", type=Path, default=Path("crosscheck_2025-03-01_to_03-03"))
    args = ap.parse_args()

    kfiles = {(s, i): p for s, i, p in args.kraken}
    bfiles = {(s, i): p for s, i, p in args.binance}
    if not kfiles or not bfiles:
        ap.error("Provide at least one --kraken and one --binance input")
    args.out.mkdir(parents=True, exist_ok=True)

    all_rows = []
    coverage = []
    for key in sorted(set(kfiles) & set(bfiles)):
        symbol, interval = key
        kd, bd = load_kraken(kfiles[key]), load_binance(bfiles[key])
        matched = compare_pair(symbol, interval, kd, bd)
        all_rows.extend(matched)
        coverage.append({
            "symbol": symbol, "interval": interval,
            "kraken_total_rows_loaded": len(kd), "binance_total_rows_loaded": len(bd),
            "matched_rows_in_window": len(matched),
            "kraken_rows_in_window": sum(in_window(t) for t in kd),
            "binance_rows_in_window": sum(in_window(t) for t in bd),
            "kraken_missing_vs_binance_timestamps": sum(in_window(t) for t in set(bd) - set(kd)),
            "binance_missing_vs_kraken_timestamps": sum(in_window(t) for t in set(kd) - set(bd)),
        })

    fields = list(all_rows[0]) if all_rows else []
    csv_path = args.out / "matched_rows.csv"
    if fields:
        with csv_path.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(all_rows)
    summary = {
        "research_window_utc": {"start_inclusive": "2025-03-01T00:00:00Z", "end_exclusive": "2025-03-04T00:00:00Z"},
        "sources": {"kraken": "Local Kraken OHLCVT archive", "binance": "Local Binance Vision Spot klines"},
        "matching_rule": "Exact UTC candle open timestamp; no interpolation or synthetic candles",
        "instrument_identity": "Kraken USD pairs kept distinct from Binance USDT pairs",
        "volume_semantics": "Base volume remains venue-specific; Binance quote volume is separately retained for daily bars",
        "coverage": coverage,
        "matched_row_count": len(all_rows),
        "outputs": [str(csv_path)] if fields else [],
        "limitations": [
            "Only supplied files and exact overlapping timestamps are compared.",
            "A missing Kraken interval may mean no trades in the Kraken archive; it is not zero-filled.",
            "This comparison is not proof of identical markets or universal venue equivalence.",
        ],
    }
    json_path = args.out / "coverage_summary.json"
    json_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)
