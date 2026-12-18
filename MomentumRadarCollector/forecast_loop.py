import json, urllib.request, uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parent
LOGS = ROOT / "logs"; LOGS.mkdir(exist_ok=True)
SNAPS   = LOGS / "universe_snapshots.jsonl"
LEDGER  = LOGS / "prediction_ledger.jsonl"
OUTCOME = LOGS / "prediction_outcomes.jsonl"
BOARD   = LOGS / "cohort_scoreboard.json"
HORIZON_H = 6
MIN_GAP_H = 2.0
MIN_LIFT = 0.05
RULE_VERSION = "mr-forecast-v0.2"
GITHUB_BASIS = ["PKT-044", "PKT-045", "PKT-049", "PKT-050"]
COHORTS = ("RAW_UP","RAW_DN","LIQ_UP","LIQ_DN","LIQ_STRICT_UP","LIQ_STRICT_DN")

def now(): return datetime.now(timezone.utc)
def iso(d): return d.strftime("%Y-%m-%dT%H:%M:%SZ")
def parse(s): return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
def append(p, obj):
    with p.open("a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")
def read(p):
    if not p.exists(): return []
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]

def fetch_universe():
    req = urllib.request.Request("https://api.kraken.com/0/public/Ticker",
        headers={"User-Agent": "MSI-ForecastLoop/0.3"})
    with urllib.request.urlopen(req, timeout=60) as r:
        payload = json.loads(r.read().decode())
    if payload.get("error"):
        raise RuntimeError("Kraken error: " + str(payload["error"]))
    out, stats = {}, {"api_pairs": 0, "excluded_zero_price": 0, "excluded_parse_error": 0}
    for pair, t in payload["result"].items():
        stats["api_pairs"] += 1
        try:
            last = float(t["c"][0])
            if last <= 0:
                stats["excluded_zero_price"] += 1; continue
            op = float(t["o"]); bid = float(t["b"][0]); ask = float(t["a"][0])
            vol = float(t["v"][1]); vwap = float(t["p"][1])
            mid = (bid + ask) / 2 if bid > 0 and ask > 0 else 0.0
            out[pair] = {
                "last": last, "utc_day_open": op,
                "change_pct": (last - op) / op * 100.0 if op > 0 else None,
                "volume_base": vol, "vwap": vwap,
                "notional_usd_approx": vol * vwap,
                "trades": int(t["t"][1]), "bid": bid, "ask": ask,
                "spread_pct": (ask - bid) / mid * 100.0 if mid > 0 else None,
                "high": float(t["h"][1]), "low": float(t["l"][1]),
            }
        except (KeyError, ValueError, IndexError, TypeError):
            stats["excluded_parse_error"] += 1; continue
    stats["measurable"] = len(out)
    return out, stats

def cohorts(f):
    ch = f["change_pct"]
    if ch is None or abs(ch) < 1.0: return []
    d = "UP" if ch > 0 else "DN"
    tags = ["RAW_" + d]
    if (f["trades"] >= 500 and f["spread_pct"] is not None
            and f["spread_pct"] <= 2.0 and f["notional_usd_approx"] >= 50000
            and f["bid"] > 0 and f["ask"] > 0):
        tags.append("LIQ_" + d)
    if f["trades"] >= 2000 and f["spread_pct"] <= 1.0:
        tags.append("LIQ_STRICT_" + d)
    return tags

def verify_due(universe, t_now):
    done = {o["prediction_id"] for o in read(OUTCOME)}
    snaps = {s["snapshot_id"]: s for s in read(SNAPS)}
    closed = 0
    for p in read(LEDGER):
        if p["prediction_id"] in done: continue
        due = parse(p["due_at_utc"])
        if t_now < due: continue
        pair = p["pair"]
        base = snaps.get(p["issue_snapshot_id"], {}).get("prices", {})
        if pair not in universe or pair not in base:
            append(OUTCOME, {"prediction_id": p["prediction_id"], "pair": pair,
                "cohort": p["cohort"], "rule_version": p["rule_version"],
                "status": "NO_DATA", "verified_at_utc": iso(t_now)})
            continue
        p0, p1 = base[pair], universe[pair]["last"]
        realized = (p1 - p0) / p0 * 100.0
        common = [k for k in base if k in universe]
        ups = sum(1 for k in common if universe[k]["last"] > base[k])
        br = ups / len(common) if common else None
        append(OUTCOME, {
            "prediction_id": p["prediction_id"], "pair": pair, "cohort": p["cohort"],
            "rule_version": p["rule_version"],
            "issued_at_utc": p["issued_at_utc"], "due_at_utc": p["due_at_utc"],
            "verified_at_utc": iso(t_now),
            "price_at_issue": p0, "price_at_due": p1,
            "realized_change_pct": round(realized, 6), "hit": realized > 0.0,
            "universe_n": len(common), "universe_ups": ups,
            "universe_base_rate": round(br, 6) if br is not None else None,
            "status": "VERIFIED",
        })
        closed += 1
    return closed

def window_stats(sub):
    stamps = sorted({r["issued_at_utc"] for r in sub})
    indep = []
    for s in stamps:
        dt = parse(s)
        if not indep or (dt - indep[-1]).total_seconds() >= HORIZON_H * 3600 - 60:
            indep.append(dt)
    pos = 0
    for s in stamps:
        rows = [r for r in sub if r["issued_at_utc"] == s]
        h = sum(1 for r in rows if r["hit"]) / len(rows)
        brs = [r["universe_base_rate"] for r in rows if r["universe_base_rate"] is not None]
        if brs and h > sum(brs) / len(brs):
            pos += 1
    return {"windows_total": len(stamps), "windows_independent": len(indep),
            "windows_positive": pos}

def rebuild_scoreboard():
    rows = [o for o in read(OUTCOME)
            if o["status"] == "VERIFIED" and o.get("rule_version") == RULE_VERSION]
    board = {"rule_version": RULE_VERSION, "updated_at_utc": iso(now()), "cohorts": {}}
    for c in COHORTS:
        sub = [r for r in rows if r["cohort"] == c]
        if not sub:
            board["cohorts"][c] = {"n": 0, "note": "no verified predictions yet"}; continue
        hits = sum(1 for r in sub if r["hit"]); prec = hits / len(sub)
        brs = [r["universe_base_rate"] for r in sub if r["universe_base_rate"] is not None]
        abr = sum(brs) / len(brs) if brs else None
        lift = (prec - abr) if abr is not None else None
        ws = window_stats(sub)
        if len(sub) < 30:
            verdict = "NOT_YET_INTERPRETABLE_n_lt_30"
        elif abr is None:
            verdict = "NO_BASE_RATE"
        elif abs(lift) < MIN_LIFT:
            verdict = "NO_MEANINGFUL_EDGE"
        elif lift > 0:
            verdict = "LIFT_POSITIVE"
        else:
            verdict = "LIFT_NEGATIVE"
        board["cohorts"][c] = {
            "n": len(sub), "hits": hits, "precision": round(prec, 6),
            "avg_universe_base_rate": round(abr, 6) if abr is not None else None,
            "lift_vs_base": round(lift, 6) if lift is not None else None,
            "mean_realized_pct": round(sum(r["realized_change_pct"] for r in sub) / len(sub), 6),
            "windows": ws, "verdict": verdict,
        }
    BOARD.write_text(json.dumps(board, indent=2, ensure_ascii=False), encoding="utf-8")
    return board

def last_issue_age_hours():
    rows = read(LEDGER)
    if not rows: return None
    latest = max(r["issued_at_utc"] for r in rows[-3000:])
    return (now() - parse(latest)).total_seconds() / 3600.0

def main():
    t = now()
    universe, stats = fetch_universe()
    sid = str(uuid.uuid4())
    append(SNAPS, {"snapshot_id": sid, "taken_at_utc": iso(t),
        "source": "Kraken Spot public REST /0/public/Ticker",
        "coverage": stats, "n": len(universe),
        "prices": {k: v["last"] for k, v in universe.items()}})
    closed = verify_due(universe, t)
    board = rebuild_scoreboard()
    age = last_issue_age_hours()
    if age is not None and age < MIN_GAP_H:
        print(json.dumps({"at": iso(t), "rule_version": RULE_VERSION,
            "coverage": stats, "closed": closed, "issued": 0,
            "skip_reason": "duplicate_guard_age_h=" + str(round(age, 2)),
            "cohorts": board["cohorts"]}, indent=2, ensure_ascii=False))
        return
    due = t + timedelta(hours=HORIZON_H)
    per_cohort = {c: 0 for c in COHORTS}
    for pair, f in universe.items():
        for c in cohorts(f):
            append(LEDGER, {
                "prediction_id": str(uuid.uuid4()),
                "rule_version": RULE_VERSION, "github_basis": GITHUB_BASIS,
                "issued_at_utc": iso(t), "due_at_utc": iso(due),
                "horizon_hours": HORIZON_H, "issue_snapshot_id": sid,
                "pair": pair, "cohort": c,
                "predicted_direction": "UP", "predicted_min_change_pct": 0.0,
                "hypothesis": "MOMENTUM" if c.endswith("_UP") else "REVERSAL",
                "features_frozen": f, "status": "OPEN",
            })
            per_cohort[c] += 1
    print(json.dumps({"at": iso(t), "rule_version": RULE_VERSION,
        "coverage": stats, "closed": closed,
        "issued": sum(per_cohort.values()), "per_cohort": per_cohort,
        "cohorts": board["cohorts"]}, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
